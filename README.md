# India CCTS compliance model

What will India's Carbon Credit Trading Scheme (CCTS) cost an aluminium producer in its first two compliance years, and do renewable power deals pay for themselves against carbon credits?

The worked example is **Hindalco Industries**, using the unit targets notified in the gazette and Hindalco's public FY2025-26 Integrated Annual Report. Unit-level performance is modelled, not reported. This is an independent learning project on public data. No client or employer data is used.

![Credit balance by unit](outputs/fig2_balance.png)

## Headline results

| Item | Result |
|---|---|
| FY2026-27 shortfall if nothing changes | 1,317,493 tCO2e |
| FY2026-27 cost at Rs 1,000 a credit | Rs 131.7 crore (Hindalco's own estimate: Rs 141 crore) |
| With planned levers | 592,137 t short at older units, 689,787 t surplus at the RTC smelters |
| Net FY2026-27 position with planned levers | gain of Rs 9.8 crore, if surplus credits sell |
| RTC renewable power cost per tCO2 avoided | Rs 1,743 |
| Checks, Excel against Python | 63 of 63 pass |

### By unit (FY2026-27, tCO2e)

| Unit | Type | Baseline GEI | Target GEI | Cut | Shortfall, no change | Balance, planned levers |
|---|---|---:|---:|---:|---:|---:|
| Mahan smelter (Singrauli) | Smelter | 15.6301 | 14.8806 | 4.8% | 280,350 | +165,061 |
| Aditya smelter (Lapanga) | Smelter | 16.1084 | 15.3120 | 4.9% | 296,261 | +524,726 |
| Hirakud smelter | Smelter | 19.1963 | 18.0637 | 5.9% | 202,543 | -160,489 |
| Renukoot smelter | Smelter | 20.5549 | 19.5543 | 4.9% | 423,958 | -317,267 |
| Belagavi refinery | Refinery | 0.5453 | 0.5207 | 4.5% | 7,112 | -7,112 |
| Utkal Alumina refinery (Rayagada) | Refinery | 0.8361 | 0.8057 | 3.6% | 74,340 | -74,340 |
| Muri refinery | Refinery | 1.3989 | 1.3105 | 6.3% | 32,930 | -32,930 |

The full list, with what would change each answer, is in [outputs/findings.md](outputs/findings.md).

## What's inside

| Path | What it is |
|---|---|
| `model/Hindalco_CCTS_compliance_model.xlsx` | Workbook with live formulas: inputs, assumptions, rules, levers, calculations, scenarios, outputs, sensitivity, data issues and 63 checks against Python |
| `ccts.py`, `charts.py` | Python engine and charts that give the same numbers |
| `hindalco_ccts.ipynb` | Notebook that runs the calculation step by step |
| `data/` | Unit targets, inputs with sources and labelled assumptions |
| `report/Hindalco_CCTS_Methodology_Report.docx` and `.pdf` | Methodology report |
| `report/Hindalco_CCTS_Deck.pptx` and `.pdf` | 13-slide summary deck |
| `outputs/` | Result tables (CSV), six charts and findings |

## How to run

```bash
pip install -r requirements.txt
python ccts.py      # rebuilds outputs/*.csv and prints the checks
python charts.py    # rebuilds the six charts
jupyter notebook hindalco_ccts.ipynb
```

Open the workbook in Excel. Blue cells are inputs. Change a value and every sheet updates.

## Rules and standards

| Source | Used for |
|---|---|
| Energy Conservation Act, 2001, as amended by the Energy Conservation (Amendment) Act, 2022 | Legal basis for carbon credit trading (section 14(w)) |
| Carbon Credit Trading Scheme, 2023 (S.O. 2825(E), 28 June 2023), as amended | Scheme design, obligated entities, carbon credit certificates (CCC) |
| Greenhouse Gases Emission Intensity Target Rules, 2025 (G.S.R. 739(E), 8 October 2025), amended 16 January 2026 | Unit baselines and FY2025-26 and FY2026-27 targets; credits (rule 5); environmental compensation at twice the price (rule 6) |
| BEE Detailed Procedure for Compliance Mechanism under CCTS, v1.0 (July 2024) | Gate-to-gate boundary, captive power as direct emissions, renewable power at zero, reporting and verification |
| CERC (Terms and Conditions for Purchase and Sale of Carbon Credit Certificates) Regulations, 2026 (notified 27 February 2026) | Trading on power exchanges, banking |
| Implementing Regulation (EU) 2026/2498 (16 November 2026; in force 19 November 2026, applies from 1 January 2026) | CBAM deduction for carbon price paid; its Annex II lists India. Used only for the hypothetical link |
| HM Treasury, UK CBAM list of qualifying carbon pricing schemes (CCTS added September 2026) | UK relief for CCTS costs from 1 January 2027 |
| Draft GEI targets for aluminium (MoEFCC, April 2025), as reported by Alcircle | Peer check against Vedanta |

## Note

This is an independent learning project built on the gazette and Hindalco Industries' public FY2025-26 disclosures. It is not affiliated with or endorsed by Hindalco and it is not legal advice. Unit-level results are modelled from public data.
