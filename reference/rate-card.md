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
