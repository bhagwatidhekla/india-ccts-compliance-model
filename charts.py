"""Charts for the CCTS compliance model. Run: python charts.py"""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import ccts

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'outputs')
GREEN, GOLD, BLUE, RUST, GREY = '#1f6f4a', '#e0a21b', '#5b8fb9', '#b5523b', '#8c8c8c'
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 11, 'axes.titlesize': 13, 'axes.titleweight': 'bold',
    'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': GREY, 'axes.grid': True,
    'grid.color': '#e6e6e6', 'axes.axisbelow': True, 'figure.dpi': 160, 'savefig.bbox': 'tight',
    'legend.frameon': False,
})
SHORT = {'MAH': 'Mahan', 'ADI': 'Aditya', 'HIR': 'Hirakud', 'REN': 'Renukoot', 'BEL': 'Belagavi', 'UTK': 'Utkal', 'MUR': 'Muri'}


def save(fig, name):
    fig.savefig(os.path.join(OUT, name)); plt.close(fig)


def fig1_smelter_gei():
    """Baseline, FY27 target and FY27 achieved with planned levers, by smelter."""
    p = ccts.run('planned').query("year == 'FY27' and subsector == 'Smelter'").set_index('id')
    ids = list(p.index); x = np.arange(len(ids)); w = 0.26
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(x - w, p.baseline_gei, w, color=GREY, label='Baseline FY2023-24')
    ax.bar(x, p.target_gei, w, color=GOLD, label='Target FY2026-27')
    ax.bar(x + w, p.achieved_gei, w, color=GREEN, label='Achieved with planned levers (model)')
    for i, k in enumerate(ids):
        ax.annotate(f'{p.target_gei[k]:.2f}', (x[i], p.target_gei[k]), textcoords='offset points', xytext=(0, 3), ha='center', fontsize=8)
        ax.annotate(f'{p.achieved_gei[k]:.2f}', (x[i] + w, p.achieved_gei[k]), textcoords='offset points', xytext=(0, 3), ha='center', fontsize=8, color=GREEN)
    ax.set_xticks(x, [SHORT[k] for k in ids]); ax.set_ylabel('tCO2e per tonne of aluminium'); ax.set_ylim(10, 22)
    ax.set_title('Smelter emission intensity: baseline, target and modelled FY2026-27')
    ax.legend(loc='upper left', fontsize=9)
    save(fig, 'fig1_smelter_gei.png')


def fig2_balance():
    """FY27 credit balance by unit, no change against planned levers."""
    nc = ccts.run('no_change').query("year == 'FY27'").set_index('id').balance_t / 1e3
    pl = ccts.run('planned').query("year == 'FY27'").set_index('id').balance_t / 1e3
    ids = list(nc.index); x = np.arange(len(ids)); w = 0.38
    fig, ax = plt.subplots(figsize=(9.5, 5))
    ax.bar(x - w / 2, nc.values, w, color=RUST, label='No change from baseline')
    ax.bar(x + w / 2, pl[ids].values, w, color=GREEN, label='Planned levers')
    for i, k in enumerate(ids):
        for v, dx in ((nc[k], -w / 2), (pl[k], w / 2)):
            ax.annotate(f'{v:,.0f}', (x[i] + dx, v), textcoords='offset points', xytext=(0, 3 if v >= 0 else -11), ha='center', fontsize=8)
    ax.axhline(0, color='black', lw=0.8)
    ax.set_xticks(x, [SHORT[k] for k in ids]); ax.set_ylabel('Thousand credits (tCO2e): surplus + / shortfall -')
    ax.set_title('FY2026-27 credit balance by unit')
    ax.legend(loc='lower left', fontsize=9)
    save(fig, 'fig2_balance.png')


def fig3_cost_scenarios():
    s = ccts.summary().set_index('scenario')
    order = ['no_change_high', 'no_change', 'planned_high', 'planned', 'planned_low']
    fig, ax = plt.subplots(figsize=(9, 4.8))
    y = np.arange(len(order))
    gross = s.loc[order, 'fy27_cost_cr']; net = s.loc[order, 'fy27_net_cr']
    ax.barh(y + 0.2, gross, 0.38, color=RUST, label='Credits to buy (gross)')
    ax.barh(y - 0.2, net, 0.38, color=GREEN, label='Net after selling surplus credits')
    for i, k in enumerate(order):
        ax.annotate(f'Rs {gross[k]:,.0f} cr', (gross[k], y[i] + 0.2), textcoords='offset points', xytext=(4, -3), fontsize=8)
        ax.annotate(f'Rs {net[k]:,.0f} cr', (max(net[k], 0), y[i] - 0.2), textcoords='offset points', xytext=(4, -3), fontsize=8)
    ax.axvline(0, color='black', lw=0.8)
    ax.axvline(ccts.d_['I']['hindalco_ccts_exposure'], color=GREY, ls='--', lw=1)
    ax.text(ccts.d_['I']['hindalco_ccts_exposure'] + 3, 2.78, "Hindalco's own\nestimate: Rs 141 cr", fontsize=8, color=GREY, va='center')
    ax.set_yticks(y, [ccts.LABELS[k] for k in order]); ax.set_xlabel('Rs crore, FY2026-27'); ax.set_xlim(-30, 300)
    ax.set_title('Cost of FY2026-27 compliance by scenario')
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.14), ncol=2, fontsize=9)
    save(fig, 'fig3_cost_scenarios.png')


def fig4_abatement():
    """CCC price against the cost of cutting a tonne with round-the-clock renewable power."""
    A = ccts.d_['A']
    prices = np.linspace(0, 2500, 100)
    fig, ax = plt.subplots(figsize=(9, 4.8))
    lo, mid, hi = ccts.abatement(A['A13']), ccts.abatement(), ccts.abatement(A['A12'])
    ax.axhspan(lo, hi, color=GOLD, alpha=0.25, label=f'Renewable RTC cost per tCO2 (captive power Rs {A["A12"]:.1f} to {A["A13"]:.1f}/kWh)')
    ax.axhline(mid, color=GOLD, lw=2)
    ax.text(60, mid + 40, f'RTC at Rs 5.25/kWh vs captive Rs {A["A11"]:.1f}: Rs {mid:,.0f} per tCO2', fontsize=9)
    ax.axvspan(A['A2'], A['A3'], color=BLUE, alpha=0.12, label='CCC price range tested (Rs 500 to 2,000)')
    ax.plot(prices, prices, color=GREEN, lw=2, label='CCC price (buy credits instead)')
    ax.set_xlabel('CCC price, Rs per tCO2e'); ax.set_ylabel('Rs per tCO2e'); ax.set_ylim(0, 2600); ax.set_xlim(0, 2500)
    ax.set_title('When does renewable power beat buying credits?')
    ax.legend(loc='upper left', fontsize=8.5)
    save(fig, 'fig4_abatement.png')


def fig5_sensitivity():
    s, base = ccts.sensitivity()
    s = s.iloc[::-1]
    fig, ax = plt.subplots(figsize=(9, 4.4))
    y = np.arange(len(s))
    ax.barh(y, s.high, color=RUST); ax.barh(y, s.low, color=GREEN)
    for i, r in enumerate(s.itertuples()):
        ax.annotate(f'{r.high:+,.1f}', (r.high, i), textcoords='offset points', xytext=(4, -3), fontsize=8)
        ax.annotate(f'{r.low:+,.1f}', (r.low, i), textcoords='offset points', xytext=(-4, -3), fontsize=8, ha='right')
    ax.axvline(0, color='black', lw=0.8)
    ax.set_yticks(y, s.driver); ax.set_xlim(-30, 50)
    ax.set_xlabel(f'Change in FY2026-27 net position, Rs crore (base {base:,.1f}; + means more to pay)')
    ax.set_title('What moves the FY2026-27 net position')
    save(fig, 'fig5_sensitivity.png')


def fig6_cbam_link():
    c = ccts.cbam_link(); I = ccts.d_['I']
    labels = ['CBAM cost per tonne\nof ingot, 2030', 'If the whole CCTS bill\nwere deducted (upper bound)', 'CCTS price per tCO2\napplied to ingot SEE']
    vals = [I['cbam_ingot_cost_2030'], c['upper_eur_per_t'], c['deduction_eur_per_t']]
    fig, ax = plt.subplots(figsize=(9, 4.6))
    bars = ax.bar(labels, vals, color=[RUST, GOLD, GREEN])
    for b, v in zip(bars, vals):
        ax.annotate(f'EUR {v:,.2f}', (b.get_x() + b.get_width() / 2, v), textcoords='offset points', xytext=(0, 3), ha='center', fontsize=9)
    ax.set_ylabel('EUR per tonne of primary ingot')
    ax.set_title('CCTS costs would barely dent the CBAM bill (hypothetical)')
    save(fig, 'fig6_cbam_link.png')


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for f in (fig1_smelter_gei, fig2_balance, fig3_cost_scenarios, fig4_abatement, fig5_sensitivity, fig6_cbam_link):
        f()
    print('charts ok')
