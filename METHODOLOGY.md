# Methodology: India CCTS compliance for Hindalco aluminium units

## 1. Question

Seven Hindalco units (four smelters, three alumina refineries) are obligated entities under the CCTS compliance mechanism. Each has a notified emission intensity target for FY2025-26 and FY2026-27. How many credits will they need or earn, what will that cost, and do the planned renewable power deals change the answer?

## 2. Rules

- **Energy Conservation Act, 2001, as amended by the Energy Conservation (Amendment) Act, 2022**: Legal basis for carbon credit trading (section 14(w)).
- **Carbon Credit Trading Scheme, 2023 (S.O. 2825(E), 28 June 2023), as amended**: Scheme design, obligated entities, carbon credit certificates (CCC).
- **Greenhouse Gases Emission Intensity Target Rules, 2025 (G.S.R. 739(E), 8 October 2025), amended 16 January 2026**: Unit baselines and FY2025-26 and FY2026-27 targets; credits (rule 5); environmental compensation at twice the price (rule 6).
- **BEE Detailed Procedure for Compliance Mechanism under CCTS, v1.0 (July 2024)**: Gate-to-gate boundary, captive power as direct emissions, renewable power at zero, reporting and verification.
- **CERC (Terms and Conditions for Purchase and Sale of Carbon Credit Certificates) Regulations, 2026 (notified 27 February 2026)**: Trading on power exchanges, banking.
- **Implementing Regulation (EU) 2026/2498 (16 November 2026; in force 19 November 2026, applies from 1 January 2026)**: CBAM deduction for carbon price paid; its Annex II lists India. Used only for the hypothetical link.
- **HM Treasury, UK CBAM list of qualifying carbon pricing schemes (CCTS added September 2026)**: UK relief for CCTS costs from 1 January 2027.
- **Draft GEI targets for aluminium (MoEFCC, April 2025), as reported by Alcircle**: Peer check against Vedanta.

## 3. Formula

For each unit and year:

- Achieved GEI = baseline GEI - lever cut / output. GEI is tCO2e per tonne of equivalent product.
- Balance = (target GEI - achieved GEI) x output x share of year. Positive balances earn credits (rule 5); negative balances must be covered by buying credits.
- FY2025-26 is a part year: 7 months, so share = 0.5833 (A5 and DI7).
- Cost = shortfall x credit price. Net = cost - surplus x the same price.
- Environmental compensation for an unmet shortfall = 2 x the average credit price (rule 6).

The boundary is gate-to-gate. Captive power counts as direct emissions. Renewable power counts at zero (BEE Detailed Procedure v1.0).

## 4. Levers

| Lever | FY2025-26 | FY2026-27 | Source |
|---|---|---|---|
| Energy efficiency | 146,888 t, shared by smelter emissions | 2 x FY2025-26 | Hindalco IAR, A8, A9 |
| Aditya RTC power (100 MW) | 114 million units supplied | Full year at 85% availability | Hindalco IAR |
| Mahan RTC power | None | 100 MW for 6 months | Assumptions A6, A7 |

Each MWh of renewable power avoids 1.004 tCO2 of captive coal power, so 1 MW running all year avoids 7,476 tCO2.

## 5. Scenarios (Rs crore)

| Scenario | FY26 cost | FY27 cost | FY27 net | Two-year net |
|---|---:|---:|---:|---:|
| No change from baseline, Rs 1,000 | 20.84 | 131.75 | 131.75 | 152.59 |
| Planned levers, Rs 1,000 | 9.60 | 59.21 | -9.77 | -4.17 |
| Planned levers, Rs 500 | 4.80 | 29.61 | -4.88 | -2.09 |
| Planned levers, Rs 2,000 | 19.21 | 118.43 | -19.53 | -8.35 |
| No change from baseline, Rs 2,000 | 41.67 | 263.50 | 263.50 | 305.17 |

## 6. Renewable power against credits

Abatement cost = (RTC tariff - captive power cost) x 1,000 / captive emission factor = (Rs 5.25 - Rs 3.5) per kWh x 1,000 / 1.004 = Rs 1,743 per tCO2. The tariff comes from the latest SECI RTC tender. The captive cost is an assumption (A11 to A13).

## 7. Sensitivity (FY2026-27 net position, base Rs -9.8 crore; negative is a net gain)

| Driver | Low | High |
|---|---:|---:|
| Mahan RTC start (none to 9 months) | -18.69 | +37.38 |
| Energy efficiency (1x to 3x FY26) | -14.69 | +14.69 |
| Aditya RTC availability (70% to 90%) | -4.40 | +13.19 |
| CCC price (Rs 500 to 2,000) | -9.77 | +4.88 |
| Output (-5% to +5%) | -6.59 | +6.59 |

## 8. Link to the EU CBAM (hypothetical)

Implementing Regulation (EU) 2026/2498 allows a deduction for a carbon price paid in the country of origin. Its Annex II lists India, and it counts baseline-and-credit systems. But only the price effectively paid can be deducted, after any free credits or other compensation, and it must be evidenced (A14). A unit that meets its target pays nothing, and no credit has traded. If the whole credit bill did count, the no-change credit bill spread over smelter emissions is Rs 50.17 (EUR 0.47) per tCO2. On 1.856 t of direct emissions per tonne of ingot (from the CBAM case study), that is EUR 0.87 per tonne.

## 9. Assumptions

| ID | Item | Value | Why |
|---|---|---|---|
| A1 | ccc_price_central | 1000 INR/tCO2e | Central CCC price. No CCC has traded yet (December 2026). Middle of the user-set range of Rs 500 to 2,000. |
| A2 | ccc_price_low | 500 INR/tCO2e | Low case, bottom of the user-set range. |
| A3 | ccc_price_high | 2000 INR/tCO2e | High case, top of the user-set range. |
| A4 | output_same_as_baseline | 1 flag | Each unit produces its FY2023-24 baseline output in FY2025-26 and FY2026-27. Hindalco's FY26 primary metal (1,336 kt) is within 1% of the smelter baseline total (1,348,583 t). |
| A5 | fy26_lever_share | 0.5833 share | Lever savings in FY2025-26 counted for 7 of 12 months, matching the prorated compliance period. |
| A6 | mahan_rtc_mw | 100 MW | Round-the-clock equivalent of the Mahan project (361 MW wind and solar plus 60 MW pumped storage). Assumed like Aditya, where about 330 MW of assets back 100 MW RTC. |
| A7 | mahan_rtc_start_month | 6 months into FY | Mahan RTC starts in Q2 FY2026-27 (IAR). Assumed from October 2026, so 6 months in FY2026-27. |
| A8 | ee_growth | 2 x FY26 savings | Energy efficiency savings repeat in FY2026-27 at the FY26 level, so savings against the FY24 baseline double by FY27. |
| A9 | ee_allocation | pro rata label | Energy efficiency savings shared between smelters in proportion to baseline emissions. Refineries get none. |
| A10 | aditya_fy26_in_baseline | 0 flag | The Aditya RTC supply started after the FY2023-24 baseline, so its FY26 and FY27 output lowers Aditya's GEI. |
| A11 | captive_cost | 3.5 INR/kWh | Cost of captive coal power at the smelters. Not published by Hindalco. Assumed; tested from Rs 3.0 to 4.5. |
| A12 | captive_cost_low | 3.0 INR/kWh | Low case for captive power cost. |
| A13 | captive_cost_high | 4.5 INR/kWh | High case for captive power cost. |
| A14 | ccc_deductible_cbam | 0 flag | Whether CBAM deducts CCTS costs as a carbon price paid. IR (EU) 2026/2498 lists India in Annex II, but only a price effectively paid and evidenced can be deducted, and no CCC has traded yet. Shown as a hypothetical upper bound only. |
| A15 | refinery_levers | 0 flag | No lever modelled for refineries; their GEI stays at baseline. |

## 10. How it compares with real CCTS analysis

| Unit | Baseline GEI | FY2025-26 cut | FY2026-27 cut |
|---|---:|---:|---:|
| Mahan smelter (Singrauli) | 15.6301 | -1.33% | -4.80% |
| Aditya smelter (Lapanga) | 16.1084 | -1.37% | -4.94% |
| Hirakud smelter | 19.1963 | -1.64% | -5.90% |
| Renukoot smelter | 20.5549 | -1.35% | -4.87% |
| Belagavi refinery | 0.5453 | -1.27% | -4.51% |
| Utkal Alumina refinery (Rayagada) | 0.8361 | -1.02% | -3.64% |
| Muri refinery | 1.3989 | none | -6.32% |
| Vedanta (draft, April 2025) | 13.4927 | -1.98% | -4.94% |

- **Hindalco's own estimate.** The no-change FY2026-27 bill at Rs 1,000 is Rs 131.7 crore, within 7% of the Rs 141 crore exposure in Hindalco's risk register. That is the strongest check on the method.
- **Peer targets.** In the April 2025 draft, Vedanta's aluminium unit had a 2.0% cut for FY2025-26 and 4.9% by FY2026-27, the same order as Hindalco's smelters. Its baseline of 13.49 t is below every Hindalco smelter, so each Hindalco smelter needs a larger cut in tonnes for the same percentage. The final gazette values for Vedanta were not checked.
- **Credit prices.** No credit had been issued or traded on any exchange by December 2026. Trading is expected in early 2027, after CERC's hearing on exchange contracts on 12 January 2027. One market commentary projects Rs 400 to 1,200 a credit, which sits in the lower half of this model's Rs 500 to 2,000 range.
- **Link to border taxes.** The EU deduction rules list India, and the UK added the CCTS to its list of qualifying schemes from January 2027. Both deduct only what was actually paid, so the hypothetical link in section 8 stays an upper bound.

## 11. Checks

The workbook calculates every case, year and unit with live formulas. The Checks sheet compares 63 values with `ccts.py`, including a hand calculation for Renukoot and a test that the no-change cost lands within 10% of Hindalco's own estimate. All pass. `ccts.checks()` runs 12 more tests in Python.
