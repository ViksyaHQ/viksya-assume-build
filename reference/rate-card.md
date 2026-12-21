# Reference rate card & benchmark seed table

Shown to the user at Step 3 of the interview, before asking for role/
location loaded hourly cost. Per the user's choice, the skill uses column
**A (Default)**, replaces it with the user's own figures, or runs a live,
sourced lookup (Choice C) and records the result here for that session only
— it is never written back to this file.

## A. Role rate card (Default — Viksya's own stated defaults)

This is the Estimation Model's own built-in rate card (`SETTINGS` tab,
`B16:D23`), carried over as-is. **These are Viksya's defaults, not
independently sourced benchmarks** — say this explicitly when showing it to
the user, so the origin of every seeded figure is clear.

| Role | Daily Rate (USD, all-in) | Default Allocation % |
|---|---|---|
| AI / ML Lead | 950 | 100% |
| Senior ML Engineer | 750 | 100% |
| Data Scientist | 650 | 100% |
| Data Engineer | 600 | 100% |
| MLOps / Platform Engineer | 700 | 100% |
| Integration / Backend Developer | 550 | 100% |
| Project / Programme Manager | 550 | 100% |
| QA / Test Engineer | 450 | 100% |

## A2. Business roles, United States (Benchmark — BLS, May 2025)

Option A above covers AI and engineering delivery roles only. For the people
whose time a use case saves (support, operations, finance, sales, marketing,
management), use this table when the team is in the **United States**. For
any other country use Choice B (client figures) or Choice C (a sourced lookup
for that role and location); do not convert these US figures by exchange rate.

Source: U.S. Bureau of Labor Statistics, Occupational Employment and Wage
Statistics, national mean hourly wage, May 2025 (Table 1,
https://www.bls.gov/news.release/ocwage.t01.htm), retrieved 2026-12-21.
Record a value from this table as `Source type: Benchmark` with that source.

These are **base wages**, not employer cost. The loaded column adds the
Estimation Model's default overhead/burden of 25% (`SETTINGS!C11`, see
section E). Say this to the user, and use the client's own burden rate if
they give one.

| Function | Occupation (BLS title) | Mean hourly wage (USD) | Loaded at +25% (USD/hour) |
|---|---|---|---|
| Customer support | Customer service representatives | 22.40 | 28.00 |
| Customer support | First-line supervisors of office and administrative support workers | 35.33 | 44.16 |
| Operations and administration | Data entry keyers | 20.82 | 26.02 |
| Operations and administration | Office clerks, general | 22.32 | 27.90 |
| Operations and administration | Secretaries and administrative assistants (except legal, medical, executive) | 23.73 | 29.66 |
| Operations and administration | Insurance claims and policy processing clerks | 25.44 | 31.80 |
| Operations and administration | Claims adjusters, examiners, and investigators | 38.66 | 48.32 |
| Finance | Billing and posting clerks | 24.55 | 30.69 |
| Finance | Bookkeeping, accounting, and auditing clerks | 25.75 | 32.19 |
| Finance | Accountants and auditors | 45.56 | 56.95 |
| Finance | Financial and investment analysts | 56.15 | 70.19 |
| Legal and HR | Paralegals and legal assistants | 33.51 | 41.89 |
| Legal and HR | Human resources specialists | 39.42 | 49.28 |
| Sales | Sales representatives of services (except advertising, insurance, financial services, travel) | 39.63 | 49.54 |
| Sales | Sales representatives, wholesale and manufacturing (except technical and scientific products) | 39.68 | 49.60 |
| Marketing | Market research analysts and marketing specialists | 43.03 | 53.79 |
| Management | Project management specialists | 53.24 | 66.55 |
| Management | Management analysts | 54.71 | 68.39 |
| Management | General and operations managers | 64.87 | 81.09 |
| Management | Sales managers | 79.02 | 98.77 |
| Management | Marketing managers | 85.47 | 106.84 |

If a role is not listed, pick the closest occupation and say which one you
used, or use Choice B or C.

## B. LLM / AI API pricing tiers (Default — Viksya's own stated defaults)

| Tier | Input ($/1M tokens) | Output ($/1M tokens) | Example models |
|---|---|---|---|
| Frontier | 15 | 60 | GPT-4o, Claude Opus, Gemini Ultra |
| Advanced | 3 | 15 | GPT-4 Turbo, Claude Sonnet |
| Standard | 0.5 | 1.5 | GPT-3.5-Turbo, Claude Haiku, Gemini Flash |
| Open Source (hosted) | 0.2 | 0.8 | Llama 3, Mistral — cloud-hosted |
| Custom / Enterprise | — | — | Enter negotiated rates directly |

## C. Independently sourced benchmark (worked example — not exhaustive)

One sourced data point is seeded here as a worked example of how Choice C
(live benchmark lookup) should be recorded. It is **not** a substitute for
running a current lookup at interview time — role/location/date combinations
not listed here must go through Choice C live, not be assumed from this
table.

| Role | Location | Benchmark (annual, base) | Source | Date retrieved |
|---|---|---|---|---|
| Data Scientist / Engineer | India | ₹625,101 (~\$7,500 at ₹83–96/USD) | [Payscale](https://www.payscale.com/research/IN/Job=Data_Scientist_%2F_Engineer/Salary) | 2026-12-18 |

This is a **base salary**, not a loaded/fully-burdened daily rate — apply
the Estimation Model's own Overhead/Burden Rate (`SETTINGS!C11`, default
25%) before using it as a daily rate input, and say so to the user rather
than presenting it as directly comparable to the table above.

## D. Time-saved-% benchmarks, by task type

**No single authoritative, numeric public benchmark was found as of
2026-12-18** for time-saved-% by task type — the sources that discuss this
(Statista/KPMG, McKinsey, Gartner) either mask the actual figures behind a
paywall or report highly task-specific, non-comparable numbers. Do not
present a number here as a sourced benchmark.

Until a better source is identified, use these as **conservative,
unsourced placeholder ranges** — record any value taken from this table as
`Source type: Consultant judgement`, never `Benchmark`, and say so to the
user:

| Task type | Conservative placeholder range |
|---|---|
| Repetitive data entry / transcription | 30–50% |
| Document/report drafting (first draft) | 20–40% |
| Code generation / review assistance | 15–35% |
| Research / information synthesis | 20–40% |
| Customer support (tier-1 triage) | 15–30% |
| Decision support / analysis | 10–25% |

If the user has a sourced figure for a task type (a named report with a
specific number, not a masked statistic), use it instead and record it as
`Source type: Benchmark` with the source and retrieval date.

## E. Model defaults (Default — the workbooks' own pre-filled values)

When the user has no figure, offer these and record them as `Source type:
Default`. They are the values pre-filled in the workbooks, read from the
current product files: AI ROI Calculator v1.1 and Location-Adjusted Edition
v2.0 (Program Config and What-If Scenarios), AI Project Estimation Model
v1.0 (SETTINGS). If the user attached a workbook, its own values take
precedence over this table.

| Setting | Default | Where it lives |
|---|---|---|
| Evaluation horizon | 3 years | ROI Program Config C12 |
| Discount rate | 10% (prefer Finance's figure; otherwise record as a placeholder to be confirmed by Finance) | ROI Program Config C13 |
| Annual cost inflation | 3% | ROI Program Config C14 |
| Benefit ramp, Year 1 / Year 2 / Year 3+ | 40% / 80% / 100% | ROI Program Config C15–C17 |
| Change-management cost buffer | 15% | ROI Program Config C18 |
| Risk / contingency buffer | 10% | ROI Program Config C19 |
| What-If levers, Conservative / Base / Aggressive | Benefit realisation −30% / 0 / +25%; cost overrun +25% / 0 / −10%; Year-1 ramp 25% / 40% / 60%; Year-2 ramp 60% / 80% / 100%; inflation 5% / 3% / 2%; discount rate 12% / 10% / 8%; contingency 15% / 10% / 5% | ROI What-If Scenarios C5:E11 |
| Working hours per day, days per week | 8 hours, 5 days | Estimation SETTINGS C9, C10 |
| Overhead / burden on base pay | 25% | Estimation SETTINGS C11 |
| Contingency reserve (estimation) | 15% | Estimation SETTINGS C12 |
| Working weeks per year | 46 (52 less about six weeks of leave and public holidays; Viksya's convention, not a workbook value) | Used for the annual benefit calculation |

Hours per person per year at these defaults: 46 weeks × 40 hours = 1,840.

## F. Turning "months to full adoption" into Year-1 and Year-2 ramp %

The ROI workbook takes a benefit ramp per year, not a number of months.
Assume adoption rises in a straight line from zero to full over *m* months.
The share of the full annual benefit achieved in each year is then:

- If *m* is 12 or less: Year 1 = 1 − *m*/24; Year 2 = 100%.
- If *m* is 13 to 24: Year 1 = 6/*m*; Year 2 = (24 − *m* + (*m*² − 144)/(2*m*)) / 12.
- Year 3 onward = 100%.

| Months to full adoption | Year 1 | Year 2 |
|---|---|---|
| 1 | 95.8% | 100.0% |
| 3 | 87.5% | 100.0% |
| 6 | 75.0% | 100.0% |
| 9 | 62.5% | 100.0% |
| 12 | 50.0% | 100.0% |
| 18 | 33.3% | 91.7% |
| 24 | 25.0% | 75.0% |

The workbook's own default (40% / 80%) is more cautious than a straight-line
ramp of the same length. Use the converted figures when the user gives a
timeline, and the workbook default when they do not; record which one.

The workbook holds one ramp for the whole programme. When use cases have
different timelines, convert each, then weight by each use case's likely
annual benefit to get the programme figure. For the What-If levers use the
longest stated timeline for Conservative and the shortest for Aggressive.
