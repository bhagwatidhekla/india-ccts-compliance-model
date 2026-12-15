"""India CCTS compliance model for Hindalco's aluminium units (public data).

GEI Target Rules 2025 (G.S.R. 739(E), 8 Oct 2025): each obligated entity must meet a GHG
emission intensity (GEI) target. Credits issued or bought = (target - achieved GEI) x output.
Run `python ccts.py` to rebuild outputs/*.csv and print the checks.
"""
import os
import pandas as pd

ROOT = os.path.dirname(os.path.abspath(__file__))
YEARS = ('FY26', 'FY27')
HOURS = 8760


def load():
    d = {k: pd.read_csv(f'{ROOT}/data/{k}.csv', keep_default_na=False) for k in ('units', 'inputs', 'assumptions')}
    u = d['units'].copy()
    u['target_fy26'] = pd.to_numeric(u['target_fy26'], errors='coerce')
    d['units'] = u
    d['I'] = {r.item: float(r.value) for r in d['inputs'].itertuples()}
    d['A'] = {r.id: (float(r.value) if r.unit not in ('label',) else r.value) for r in d['assumptions'].itertuples()}
    return d


def rtc_tonnes(mw, cuf, months, ef):
    """tCO2 avoided when round-the-clock renewable power replaces captive coal power."""
    return mw * HOURS * cuf * months / 12 * ef


def levers(d, year, o=None):
    """Annual tCO2e cut against the FY2023-24 baseline, by unit, for one year."""
    I, A = d['I'], dict(d['A'], **(o or {}))
    ef = I['captive_ef']; cuf = A.get('aditya_cuf', I['aditya_rtc_cuf'])
    u = d['units']; sm = u[u.subsector == 'Smelter']
    base_em = dict(zip(sm.id, sm.output_t * sm.baseline_gei))
    tot = sum(base_em.values())
    ee = I['ee_savings_fy26'] * (1 if year == 'FY26' else A['A8'])
    cut = {i: ee * base_em[i] / tot for i in base_em}
    if year == 'FY26':
        cut['ADI'] += I['aditya_rtc_mu_fy26'] * 1000 * ef  # million kWh x 1,000 = MWh, x tCO2/MWh
    else:
        cut['ADI'] += rtc_tonnes(I['aditya_rtc_mw'], cuf, 12, ef)
        cut['MAH'] += rtc_tonnes(A['A6'], I['aditya_rtc_cuf'], A['A7'], ef)
    return cut


def run(scenario='planned', price=None, o=None):
    """Unit-by-year balance. balance > 0 is surplus credits; < 0 is a shortfall to buy."""
    I, A = d_['I'], dict(d_['A'], **(o or {}))
    p = A['A1'] if price is None else price
    out_scale = A.get('output_scale', 1.0)
    rows = []
    for year in YEARS:
        cut = levers(d_, year, o) if scenario != 'no_change' else {}
        share = I['fy26_months'] / 12 if year == 'FY26' else 1.0
        for r in d_['units'].itertuples():
            target = r.target_fy26 if year == 'FY26' else r.target_fy27
            if pd.isna(target):
                continue
            output = r.output_t * out_scale
            achieved = r.baseline_gei - cut.get(r.id, 0) / output
            bal = (target - achieved) * output * share
            rows.append(dict(year=year, id=r.id, unit=r.unit, subsector=r.subsector, output_period_t=output * share,
                             baseline_gei=r.baseline_gei, target_gei=target, achieved_gei=achieved,
                             balance_t=bal, shortfall_t=max(0, -bal), surplus_t=max(0, bal),
                             cost_inr=max(0, -bal) * p, value_inr=max(0, bal) * p, ec_inr=max(0, -bal) * p * I['ec_multiple']))
    return pd.DataFrame(rows)


d_ = load()

SCENARIOS = {
    'no_change': dict(scenario='no_change'),
    'planned': dict(scenario='planned'),
    'planned_low': dict(scenario='planned', price=d_['A']['A2']),
    'planned_high': dict(scenario='planned', price=d_['A']['A3']),
    'no_change_high': dict(scenario='no_change', price=d_['A']['A3']),
}
LABELS = {'no_change': 'No change from baseline, Rs 1,000', 'planned': 'Planned levers, Rs 1,000',
          'planned_low': 'Planned levers, Rs 500', 'planned_high': 'Planned levers, Rs 2,000',
          'no_change_high': 'No change from baseline, Rs 2,000'}
CR = 1e7  # rupees in a crore


def totals(df):
    g = df.groupby('year')
    return pd.DataFrame({'shortfall_t': g.shortfall_t.sum(), 'surplus_t': g.surplus_t.sum(),
                         'cost_cr': g.cost_inr.sum() / CR, 'value_cr': g.value_inr.sum() / CR,
                         'net_cr': (g.cost_inr.sum() - g.value_inr.sum()) / CR})


def summary(write=False):
    rows = []
    for k, kw in SCENARIOS.items():
        t = totals(run(**kw))
        rows.append(dict(scenario=k, label=LABELS[k],
                         fy26_shortfall_t=t.loc['FY26', 'shortfall_t'], fy26_surplus_t=t.loc['FY26', 'surplus_t'],
                         fy27_shortfall_t=t.loc['FY27', 'shortfall_t'], fy27_surplus_t=t.loc['FY27', 'surplus_t'],
                         fy26_cost_cr=t.loc['FY26', 'cost_cr'], fy27_cost_cr=t.loc['FY27', 'cost_cr'],
                         fy27_net_cr=t.loc['FY27', 'net_cr'], two_year_cost_cr=t.cost_cr.sum(), two_year_net_cr=t.net_cr.sum()))
    s = pd.DataFrame(rows)
    if write:
        s.to_csv(f'{ROOT}/outputs/scenarios.csv', index=False)
    return s


def abatement(captive_cost=None):
    """Cost of round-the-clock renewable power per tCO2 avoided, in rupees."""
    I, A = d_['I'], d_['A']
    c = A['A11'] if captive_cost is None else captive_cost
    return (I['rtc_tariff'] - c) * 1000 / I['captive_ef']


def rtc_gap(write=False):
    """MW of round-the-clock renewable power each smelter needs to close its FY27 shortfall."""
    I = d_['I']
    df = run('planned')
    f = df[(df.year == 'FY27') & (df.subsector == 'Smelter')].copy()
    per_mw = rtc_tonnes(1, I['aditya_rtc_cuf'], 12, I['captive_ef'])
    f['rtc_mw_needed'] = f.shortfall_t / per_mw
    f['rtc_premium_cr'] = f.shortfall_t * abatement() / CR
    f['ccc_cost_cr'] = f.cost_inr / CR
    out = f[['id', 'unit', 'shortfall_t', 'surplus_t', 'rtc_mw_needed', 'rtc_premium_cr', 'ccc_cost_cr']]
    if write:
        out.to_csv(f'{ROOT}/outputs/rtc_gap_fy27.csv', index=False)
    return out, per_mw


def cbam_link():
    """Hypothetical: if CBAM accepted CCTS costs as a carbon price paid (A14), what would it save per tonne of ingot?"""
    I = d_['I']
    df = run('no_change')
    sm = df[(df.year == 'FY27') & (df.subsector == 'Smelter')]
    cost = sm.cost_inr.sum()
    emis = (sm.output_period_t * sm.achieved_gei).sum()
    price_per_t = cost / emis                                   # rupees per tCO2e of smelter emissions
    per_ingot_deduction = price_per_t * I['cbam_ingot_see'] / I['eur_inr']
    upper = cost / sm.output_period_t.sum() / I['eur_inr']      # whole CCC bill put on each tonne of ingot
    return dict(effective_price_inr=price_per_t, effective_price_eur=price_per_t / I['eur_inr'],
                deduction_eur_per_t=per_ingot_deduction, upper_eur_per_t=upper,
                share_of_cbam_2030=upper / I['cbam_ingot_cost_2030'])


SENS = [  # (label, low overrides, high overrides, price low, price high)
    ('CCC price (Rs 500 to 2,000)', {}, {}, 500, 2000),
    ('Output (-5% to +5%)', {'output_scale': 0.95}, {'output_scale': 1.05}, None, None),
    ('Mahan RTC start (none to 9 months)', {'A7': 0}, {'A7': 9}, None, None),
    ('Aditya RTC availability (70% to 90%)', {'aditya_cuf': 0.70}, {'aditya_cuf': 0.90}, None, None),
    ('Energy efficiency (1x to 3x FY26)', {'A8': 1}, {'A8': 3}, None, None),
]


def sensitivity(write=False):
    """Swing in Hindalco's FY27 net position: credits bought less credits sold (planned levers, Rs 1,000)."""
    base = totals(run('planned')).loc['FY27', 'net_cr']
    rows = []
    for lab, lo, hi, plo, phi in SENS:
        a = totals(run('planned', price=plo, o=lo)).loc['FY27', 'net_cr'] - base
        b = totals(run('planned', price=phi, o=hi)).loc['FY27', 'net_cr'] - base
        rows.append(dict(driver=lab, low=min(a, b), high=max(a, b), swing=abs(b - a)))
    s = pd.DataFrame(rows).sort_values('swing', ascending=False).reset_index(drop=True)
    if write:
        s.to_csv(f'{ROOT}/outputs/sensitivity_fy27.csv', index=False)
    return s, base


def _ee_share(uid, year='FY26'):
    u = d_['units']; sm = u[u.subsector == 'Smelter']
    em = sm.output_t * sm.baseline_gei
    return d_['I']['ee_savings_fy26'] * float(em[sm.id == uid].iloc[0] / em.sum())


def checks():
    out = []
    t = lambda name, ok: out.append((name, bool(ok)))
    u = d_['units']
    nc = run('no_change')
    f27 = nc[nc.year == 'FY27']
    t('Seven Hindalco units, four smelters', len(u) == 7 and (u.subsector == 'Smelter').sum() == 4)
    t('Every FY27 target is below baseline', (u.target_fy27 < u.baseline_gei).all())
    t('Smelter baseline output within 1% of FY26 primary metal',
      abs(u[u.subsector == 'Smelter'].output_t.sum() / (d_['I']['hindalco_primary_al_fy26'] * 1000) - 1) < 0.01)
    t('No change: no unit has a surplus', (nc.surplus_t == 0).all())
    t('Muri has no FY26 obligation', nc[(nc.year == 'FY26') & (nc.id == 'MUR')].empty)
    t('FY27 shortfall equals hand calculation for Renukoot',
      abs(f27[f27.id == 'REN'].shortfall_t.iloc[0] - 423704 * (20.5549 - 19.5543)) < 1)
    exp = totals(nc).loc['FY27', 'cost_cr']
    t('No change FY27 cost within 10% of Hindalco own estimate (Rs 141 crore)', abs(exp / d_['I']['hindalco_ccts_exposure'] - 1) < 0.10)
    t('Price scales cost linearly', abs(totals(run('planned', 2000)).cost_cr.sum() - 2 * totals(run('planned')).cost_cr.sum()) < 1e-6)
    t('Levers never raise a shortfall', (totals(run('planned')).shortfall_t <= totals(nc).shortfall_t + 1e-6).all())
    t('Aditya FY26 RTC cut close to Hindalco estimate of about 100,000 t', 90000 < levers(d_, 'FY26')['ADI'] - _ee_share('ADI') < 130000)
    t('Abatement cost positive at central captive cost', abatement() > 0)
    t('CBAM upper bound under 20% of 2030 CBAM cost', cbam_link()['share_of_cbam_2030'] < 0.20)
    return out


if __name__ == '__main__':
    os.makedirs(f'{ROOT}/outputs', exist_ok=True)
    for k, kw in SCENARIOS.items():
        run(**kw).to_csv(f'{ROOT}/outputs/units_{k}.csv', index=False)
    print(summary(write=True).round(2).to_string())
    print(rtc_gap(write=True)[0].round(1).to_string())
    print('abatement Rs/t', round(abatement()))
    print(cbam_link())
    print(sensitivity(write=True)[0].round(2).to_string())
    c = checks(); print(f"{sum(ok for _, ok in c)} of {len(c)} checks pass")
    for n, ok in c:
        if not ok:
            print('FAIL', n)
