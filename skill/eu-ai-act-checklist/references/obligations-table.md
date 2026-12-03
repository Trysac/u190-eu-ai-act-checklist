# Obligations table

Source: Regulation (EU) 2024/1689 (EU AI Act) as amended by Regulation (EU) 2026/1744
(published in the Official Journal 24 July 2026; in force 27 July 2026), application dates from
Article 113. Last verified against EUR-Lex: 2026-12-01.

This is not legal advice. Re-verify the dates against EUR-Lex before relying on them; a later
amendment may move them.

| Obligation | Applies from |
|---|---|
| Art. 4 AI literacy measures, Art. 5(1)(a)-(h) prohibited practices | 2025-02-02 |
| Art. 53 general-purpose AI models (models placed before 2025-08-02: by 2027-08-02) | 2025-08-02 |
| Art. 50 transparency (Art. 50(2) for generative systems placed before 2026-08-02: by 2026-12-02); Art. 49(2) registration of an Art. 6(3) exception | 2026-08-02 |
| Art. 5(1)(ba) and (bb), added by Regulation (EU) 2026/1744 | 2026-12-02 |
| High-risk obligations (Arts 6(4), 9-15, 17, 26, 27, 43, 49, 72, 73), Annex III systems | 2027-12-02 |
| The same obligations for systems that are high-risk only through Annex I | 2028-08-02 |

## Row detail (ids used by `scripts/assess.py`)

| id | Article | Obligation | Role | Applies from |
|---|---|---|---|---|
| art4 | Art. 4 | AI literacy measures | all | 2025-02-02 |
| art5 | Art. 5(1)(a)-(h) | Prohibited practice: do not place on the market or use | all | 2025-02-02 |
| art5_ba_bb | Art. 5(1)(ba), (bb) | Prohibited practice (added by 2026/1744) | all | 2026-12-02 |
| art6_4 | Art. 6(4) | Document the Art. 6(3) assessment before placing on the market | provider | 2027-12-02 |
| art49_2 | Art. 49(2) | Registration of the Art. 6(3) exception | provider | 2026-08-02 |
| art9 | Art. 9 | Risk management system | provider, high-risk | 2027-12-02 (Annex I only: 2028-08-02) |
| art10 | Art. 10 | Data and data governance | provider, high-risk | same |
| art11 | Art. 11 | Technical documentation | provider, high-risk | same |
| art12 | Art. 12 | Record-keeping (logs) | provider, high-risk | same |
| art13 | Art. 13 | Transparency and instructions for deployers | provider, high-risk | same |
| art14 | Art. 14 | Human oversight | provider, high-risk | same |
| art15 | Art. 15 | Accuracy, robustness and cybersecurity | provider, high-risk | same |
| art17 | Art. 17 | Quality management system | provider, high-risk | same |
| art43 | Art. 43 | Conformity assessment | provider, high-risk | same |
| art49 | Art. 49 | Registration in the EU database | provider, high-risk through Annex III | 2027-12-02 |
| art72 | Art. 72 | Post-market monitoring | provider, high-risk | same as art9 |
| art73 | Art. 73 | Serious incident reporting | provider, high-risk | same as art9 |
| art26 | Art. 26 | Deployer obligations | deployer, high-risk | 2027-12-02 (Annex I only: 2028-08-02) |
| art27 | Art. 27 | Fundamental rights impact assessment (check whether Art. 27(1) applies) | deployer, high-risk | same |
| art50_1 | Art. 50(1) | Inform people they interact with an AI system | provider | 2026-08-02 |
| art50_2 | Art. 50(2) | Mark synthetic content as machine-readable | provider | 2026-08-02 |
| art50_3 | Art. 50(3) | Inform people exposed to emotion recognition or biometric categorisation | deployer | 2026-08-02 |
| art50_4 | Art. 50(4) | Disclose deep fakes | deployer | 2026-08-02 |
| art53 | Art. 53 | GPAI provider obligations | provider | 2025-08-02 |

## Date notes

- Articles 43, 49, 72 and 73 fall outside Article 113(c), so on a literal reading they apply from
  2026-08-02. They bind a provider through Article 16, whose obligations apply from the high-risk
  dates above, so the table uses those dates. This reading is not confirmed by official guidance;
  say so in the report and recommend counsel confirm it.
- Art. 111(3): a general-purpose AI model placed on the market before 2025-08-02 must comply by
  2027-08-02.
- Art. 111(4): a generative system placed on the market before 2026-08-02 must comply with
  Art. 50(2) by 2026-12-02.
- Art. 6(3): an Annex III system that performs profiling of natural persons is always high-risk.

Official texts: https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng and
https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng
