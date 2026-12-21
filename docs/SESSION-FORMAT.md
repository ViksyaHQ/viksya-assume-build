# Session file format

The skill keeps everything the user answers in one JSON file (the session
record). `scripts/build_outputs.py` reads it to produce the Assumption
Register and, for each verified workbook, a filled copy. The same file lets a
user pause and resume. `examples/sample-session.json` is a short example.

This page is generated from the field maps in `scripts/build_outputs.py`, so
the keys and cells below are exactly what the script writes.

## Rules

- Include only the sections for products in scope. Unknown keys are skipped
  and reported as warnings; nothing else is written.
- Send amounts and percentages as numbers: `0.12` for 12%, `41400` for
  $41,400. Text that is a number ("41400", "12%", "1,250") is converted to a
  number; other text is written as typed.
- A key with three cells takes a list of three values; a key with two cells
  takes a list of two. A list of the wrong length is skipped with a warning.
- The script never writes to a formula cell. It writes only the cells below.

## Top-level keys

| Key | Used for | Shape |
|---|---|---|
| `_status` | Session state | `"complete"`, or `"partial"` with `"_next_question": n` to resume |
| `program_config` | ROI and Location-Adjusted | object of single values |
| `costs` | ROI and Location-Adjusted | object of `[one_time, annual_recurring]` |
| `benefits` | ROI and Location-Adjusted | object of single values (full annual benefit) |
| `scenario_levers` | ROI and Location-Adjusted | object of `[conservative, base, aggressive]` |
| `benefits_extra` | Location-Adjusted only | object of single values |
| `market_config` | Location-Adjusted only | object of single values |
| `settings` | Estimation Model | object of single values |
| `rate_card_overrides` | Estimation Model | object keyed by role: `{"daily_rate": n, "allocation_pct": n}` |
| `project_setup` | Estimation Model | object; phases take `[name, type, weeks]`, team rows `[people, allocation]` |
| `effort_activities` | Estimation Model | object keyed by row number (string): `{"name": text, "D".."K": person-days}` |
| `non_linearity` | Estimation Model | object of single values |
| `llm_cost_rows` | Estimation Model | object keyed by row number (string): `{"name", "calls_per_month", "input_tokens", "output_tokens", "pricing_tier"}` |
| `assumption_register_rows` | Always | list of row objects (columns below) |

## ROI Calculator v1.1 and Location-Adjusted Edition v2.0

### `program_config`
Sheet `⚙️ Program Config`. Single values.

| Key | Cell(s) |
|---|---|
| `program_name` | C4 |
| `program_sponsor` | C5 |
| `organization` | C6 |
| `program_type` | C7 |
| `program_description` | C8 |
| `evaluation_date` | C9 |
| `evaluation_horizon_years` | C12 |
| `discount_rate` | C13 |
| `annual_cost_inflation` | C14 |
| `benefit_ramp_y1` | C15 |
| `benefit_ramp_y2` | C16 |
| `benefit_ramp_y3plus` | C17 |
| `change_mgmt_buffer_pct` | C18 |
| `risk_contingency_pct` | C19 |
| `currency_symbol` | C20 |
| `risk_high_complexity` | C23 |
| `risk_vendor_dependency` | C24 |
| `risk_novel_tech` | C25 |
| `risk_change_mgmt` | C26 |
| `risk_regulatory` | C27 |
| `dev_cost_low_adj_pct` | C33 |
| `dev_cost_high_adj_pct` | C34 |

### `costs`
Sheet `💰 Cost Model`. Each key takes `[one_time, annual_recurring]`: column C is the Year-0 one-time amount, column D the annual recurring amount. For a recurring cost that starts later or changes, see SKILL.md Step 4.

| Key | Cell(s) |
|---|---|
| `platform_licenses_setup` | C5, D5 |
| `systems_integration_api` | C6, D6 |
| `data_engineering_pipeline` | C7, D7 |
| `custom_model_dev` | C8, D8 |
| `infra_cloud_setup` | C9, D9 |
| `vendor_si_implementation_fee` | C10, D10 |
| `internal_it_labor_impl` | C11, D11 |
| `platform_saas_subscription` | C13, D13 |
| `cloud_infra_compute` | C14, D14 |
| `vendor_managed_service_fee` | C15, D15 |
| `internal_it_support` | C16, D16 |
| `model_retraining_mlops` | C17, D17 |
| `training_upskilling` | C19, D19 |
| `change_mgmt_program` | C20, D20 |
| `internal_program_mgmt` | C21, D21 |
| `communication_adoption` | C22, D22 |
| `governance_compliance_setup` | C24, D24 |
| `cybersecurity_privacy_assess` | C25, D25 |
| `legal_contractual` | C26, D26 |

### `benefits`
Sheet `📈 Benefits Model`. Full annual benefit, before ramp-up.

| Key | Cell(s) |
|---|---|
| `fte_time_savings` | C5 |
| `rework_reduction` | C6 |
| `faster_cycle_times` | C7 |
| `reduced_manual_reporting` | C8 |
| `accelerated_decisions` | C9 |
| `avoided_headcount_growth` | C11 |
| `reduced_vendor_spend` | C12 |
| `it_infra_cost_reduction` | C13 |
| `reduced_waste` | C14 |
| `license_consolidation` | C15 |
| `revenue_faster_ttm` | C17 |
| `sales_productivity` | C18 |
| `customer_retention` | C19 |
| `new_ai_enabled_revenue` | C20 |
| `avoided_regulatory_fines` | C22 |
| `reduced_fraud_security` | C23 |
| `audit_readiness` | C24 |
| `employee_experience` | C26 |
| `brand_positioning` | C27 |
| `data_monetization` | C28 |

### `scenario_levers`
Sheet `🔀 What-If Scenarios`. Each key takes `[conservative, base, aggressive]`.

| Key | Cell(s) |
|---|---|
| `benefit_realization_adj_pct` | C5, D5, E5 |
| `cost_overrun_adj_pct` | C6, D6, E6 |
| `benefit_ramp_y1_pct` | C7, D7, E7 |
| `benefit_ramp_y2_pct` | C8, D8, E8 |
| `annual_cost_inflation_pct` | C9, D9, E9 |
| `discount_rate` | C10, D10, E10 |
| `risk_contingency_pct` | C11, D11, E11 |

### `benefits_extra` (Location-Adjusted only)
Sheet `📈 Benefits Model`. Single values.

| Key | Cell(s) |
|---|---|
| `new_customer_segment_revenue` | C33 |
| `long_tail_revenue_uplift` | C34 |
| `language_inclusion_retention` | C35 |
| `extended_hours_value` | C36 |

### `market_config` (Location-Adjusted only)
Sheet `🌍 Market Config`. Single values. `deployment_market` and `primary_language` must match the workbook's Parameters list exactly; otherwise they are left blank and reported.

| Key | Cell(s) |
|---|---|
| `deployment_market` | C4 |
| `usd_exchange_rate` | C8 |
| `local_monthly_cost_of_role` | C11 |
| `primary_language` | C17 |
| `secondary_language_pct` | C22 |

## AI Project Estimation Model v1.0

### `settings`
Sheet `SETTINGS`. Single values.

| Key | Cell(s) |
|---|---|
| `organisation_name` | C7 |
| `currency_symbol` | C8 |
| `working_hours_per_day` | C9 |
| `working_days_per_week` | C10 |
| `overhead_burden_pct` | C11 |
| `contingency_reserve_pct` | C12 |

### `rate_card_overrides`
Role keys (row in `SETTINGS`): `ai_ml_lead` (16), `senior_ml_engineer` (17), `data_scientist` (18), `data_engineer` (19), `mlops_platform_engineer` (20), `integration_backend_developer` (21), `project_programme_manager` (22), `qa_test_engineer` (23). Only the roles listed are changed; the rest keep the workbook's built-in rates.

### `project_setup`
Sheet `PROJECT SETUP`. Single values, phases `[name, type, duration_weeks]`, team rows `[people, allocation]`.

| Key | Cell(s) |
|---|---|
| `project_name` | C7 |
| `project_code` | C8 |
| `project_sponsor` | C10 |
| `estimation_owner` | C11 |
| `estimation_revision` | C13 |
| `project_type` | C17 |
| `delivery_methodology` | C18 |
| `sprint_length` | C19 |
| `phase_1` | C24, D24, E24 |
| `phase_2` | C25, D25, E25 |
| `phase_3` | C26, D26, E26 |
| `phase_4` | C27, D27, E27 |
| `phase_5` | C28, D28, E28 |
| `phase_6` | C29, D29, E29 |
| `team_ai_ml_lead` | C33, D33 |
| `team_senior_ml_engineer` | C34, D34 |
| `team_data_scientist` | C35, D35 |
| `team_data_engineer` | C36, D36 |
| `team_mlops_platform_engineer` | C37, D37 |
| `team_integration_backend_developer` | C38, D38 |
| `team_project_programme_manager` | C39, D39 |
| `team_qa_test_engineer` | C40, D40 |

### `effort_activities`
Sheet `EFFORT EST.`. Keys are row numbers as strings. Valid rows: phase 1: 10–15, phase 2: 20–25, phase 3: 30–35, phase 4: 40–45, phase 5: 50–55, phase 6: 60–65. Role columns D, E, F, G, H, I, J, K follow the rate-card role order above.

### `non_linearity`
Sheet `NON-LINEARITY`. Single values.

| Key | Cell(s) |
|---|---|
| `data_readiness_score` | C7 |
| `model_complexity` | C8 |
| `training_iteration_cycles` | C9 |
| `domain_novelty` | C10 |
| `infra_deployment_complexity` | C11 |

### `llm_cost_rows`
Sheet `LLM COSTS`. Keys are row numbers 15–24 as strings; columns B–F hold name, calls per month, input tokens, output tokens and pricing tier.

## `assumption_register_rows`

One object per assumption. Columns: `ID`, `Use case`, `Category`, `Description`, `Low`, `Likely`, `High`, `Unit`, `Source type`, `Source detail`, `Confidence`, `Owner`, `Validate by`. Missing columns are left blank.

## What the script prints

On completion it prints a summary to standard output: the Assumption
Register path and row count; for each workbook, whether it verified, how
many input cells were written on each sheet, and the output path (or why it
was not written); then any warnings. Verification messages also go to
standard error. Recalculate each filled workbook in Excel or LibreOffice
before reading any result.
