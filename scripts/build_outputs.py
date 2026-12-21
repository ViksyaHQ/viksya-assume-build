"""
AI Assumption Builder — output writer.

Encodes the exact input-cell field mapping for three Viksya products, as
recorded against these workbook versions:

  - AI_ROI_Calculator_v1_1.xlsx                         ("ROI")
  - AI_Investment_ROI_Model_v2_0_Location_Adjusted.xlsx ("LOC")
  - AI_Project_Estimation_Model_v1.0.xlsx               ("EST")

Mapping was recorded by detecting each workbook's actual input-cell font
color (ROI/LOC use FF0000FF; EST uses FF0070C0) and reading the row label
immediately to the left of every such cell — not guessed from the user
manuals. If a future workbook version changes these addresses, this
mapping will silently write into the wrong cell, which is why verify()
below checks structure before any write ever happens.

This script is deliberately free of any proprietary formula, weighting, or
scoring logic belonging to the underlying products — it only writes to
labeled input cells. Nothing here reads or reproduces a formula's content
beyond checking that a cell IS a formula (starts with "=") for
verification purposes.

Usage (called by the skill's build step, not run directly for the user).
The session JSON format is documented in docs/SESSION-FORMAT.md. On
completion the script prints a summary to stdout: files written, input
cells written per sheet, and any warnings.

    python build_outputs.py --session session.json \
        --roi attached_roi_copy.xlsx \
        --est attached_est_copy.xlsx \
        --out-dir outputs/

Requires: openpyxl. If code execution / openpyxl is unavailable on the
platform, the skill falls back to the Markdown/CSV path described in
SKILL.md and never calls this script.
"""

from __future__ import annotations
import csv
import json
import sys
from dataclasses import dataclass, field
from pathlib import Path

try:
    import openpyxl
except ImportError:  # pragma: no cover
    openpyxl = None


# ---------------------------------------------------------------------------
# Expected structure, for verification (T6: wrong/modified file -> report,
# ask, never write)
# ---------------------------------------------------------------------------

ROI_SHEETS = [
    "🏠 Cover", "📋 Instructions", "⚙️ Program Config", "💰 Cost Model",
    "📈 Benefits Model", "📊 ROI Dashboard", "🔀 What-If Scenarios",
    "🚪 Gate Planner", "🌡️ Sensitivity", "📄 Executive Summary", "Licence",
]

LOC_SHEETS = ROI_SHEETS[:3] + ["🌍 Market Config"] + ROI_SHEETS[3:] + [
    "Parameters",
]

EST_SHEETS = [
    "COVER", "INSTRUCTIONS", "SETTINGS", "PROJECT SETUP", "EFFORT EST.",
    "NON-LINEARITY", "LLM COSTS", "INFRA & LICENSES", "RISK",
    "COST SUMMARY", "DASHBOARD", "Licence",
]

# A handful of cells that MUST be formulas (not overwritten by the user) in
# a genuine, unmodified copy. If any of these is no longer a formula, the
# file has likely been altered — flag for the user rather than writing.
ROI_FORMULA_SENTINELS = {
    "⚙️ Program Config": ["C28", "C29", "C35", "C36", "C37"],
}
# ROI Calculator v1.1 ships Program Config C28 (Composite Risk Score) as a typed
# value, not a formula, so C28 is not a sentinel for the standard edition. The
# Location-Adjusted Edition calculates it (=SUM(C23:C27)) and keeps the check.
ROI_V11_FORMULA_SENTINELS = {
    sheet: [c for c in cells if not (sheet == "⚙️ Program Config" and c == "C28")]
    for sheet, cells in ROI_FORMULA_SENTINELS.items()
}
EST_FORMULA_SENTINELS = {
    "NON-LINEARITY": ["C25"],
    "RISK": ["C21", "C22", "C23"],
}


def _is_formula(cell) -> bool:
    return isinstance(cell.value, str) and cell.value.startswith("=")


def verify(path: Path, product: str, accept_differences: bool = False) -> tuple[bool, str]:
    """Returns (ok, message). Never raises on a bad file — callers must
    check ok before writing. Wrong product or edition is always refused.
    Edited calculated cells are refused unless the user has been told and
    chose to proceed (accept_differences=True); the file's own results then
    govern. This skill is soft-gated, so a refusal means the product falls
    back to standalone paste-ready tables, not a stop."""
    if openpyxl is None:
        return False, "openpyxl is not available in this session."
    try:
        wb = openpyxl.load_workbook(path, data_only=False)
    except Exception as e:  # noqa: BLE001
        return False, f"Could not open the file as an Excel workbook: {e}"

    expected = {"ROI": ROI_SHEETS, "LOC": LOC_SHEETS, "EST": EST_SHEETS}[product]
    missing = [s for s in expected if s not in wb.sheetnames]
    if missing:
        return False, (
            f"This doesn't look like a {product} workbook (or is from a "
            f"different version) — missing expected tab(s): {missing}."
        )

    if product == "ROI" and "🌍 Market Config" in wb.sheetnames:
        return False, ("This file has a Market Config tab: it looks like the "
                       "Location-Adjusted Edition, not the standard ROI Calculator.")
    sentinels = {"ROI": ROI_V11_FORMULA_SENTINELS, "LOC": ROI_FORMULA_SENTINELS,
                 "EST": EST_FORMULA_SENTINELS}[product]
    broken = []
    for sheet, cells in sentinels.items():
        if sheet not in wb.sheetnames:
            continue
        ws = wb[sheet]
        for addr in cells:
            if not _is_formula(ws[addr]):
                broken.append(f"{sheet}!{addr}")
    if broken:
        note = ("Some calculated cells no longer contain formulas, so this file "
                f"may have been edited: {broken}.")
        if accept_differences:
            return True, "Proceeding with differences accepted by the user: " + note
        return False, note + " Tell the user and ask whether to proceed."

    return True, "Verified."


# ---------------------------------------------------------------------------
# Field mapping — row label -> cell address, per sheet, per workbook
# ---------------------------------------------------------------------------

@dataclass
class FieldMap:
    sheet: str
    cells: dict  # label -> coordinate


ROI_PROGRAM_CONFIG = FieldMap("⚙️ Program Config", {
    "program_name": "C4", "program_sponsor": "C5", "organization": "C6",
    "program_type": "C7", "program_description": "C8", "evaluation_date": "C9",
    "evaluation_horizon_years": "C12", "discount_rate": "C13",
    "annual_cost_inflation": "C14", "benefit_ramp_y1": "C15",
    "benefit_ramp_y2": "C16", "benefit_ramp_y3plus": "C17",
    "change_mgmt_buffer_pct": "C18", "risk_contingency_pct": "C19",
    "currency_symbol": "C20",
    "risk_high_complexity": "C23", "risk_vendor_dependency": "C24",
    "risk_novel_tech": "C25", "risk_change_mgmt": "C26",
    "risk_regulatory": "C27",
    "dev_cost_low_adj_pct": "C33", "dev_cost_high_adj_pct": "C34",
})

# 18 cost line items, each with Year-0 one-time (col C) and Annual
# Recurring (col D)
ROI_COST_MODEL = FieldMap("💰 Cost Model", {
    "platform_licenses_setup":        ("C5", "D5"),
    "systems_integration_api":        ("C6", "D6"),
    "data_engineering_pipeline":      ("C7", "D7"),
    "custom_model_dev":               ("C8", "D8"),
    "infra_cloud_setup":              ("C9", "D9"),
    "vendor_si_implementation_fee":   ("C10", "D10"),
    "internal_it_labor_impl":         ("C11", "D11"),
    "platform_saas_subscription":     ("C13", "D13"),
    "cloud_infra_compute":            ("C14", "D14"),
    "vendor_managed_service_fee":     ("C15", "D15"),
    "internal_it_support":            ("C16", "D16"),
    "model_retraining_mlops":         ("C17", "D17"),
    "training_upskilling":            ("C19", "D19"),
    "change_mgmt_program":            ("C20", "D20"),
    "internal_program_mgmt":          ("C21", "D21"),
    "communication_adoption":         ("C22", "D22"),
    "governance_compliance_setup":    ("C24", "D24"),
    "cybersecurity_privacy_assess":   ("C25", "D25"),
    "legal_contractual":              ("C26", "D26"),
})

# 20 core benefit line items (Full Annual Benefit, col C)
ROI_BENEFITS_MODEL = FieldMap("📈 Benefits Model", {
    "fte_time_savings": "C5", "rework_reduction": "C6",
    "faster_cycle_times": "C7", "reduced_manual_reporting": "C8",
    "accelerated_decisions": "C9",
    "avoided_headcount_growth": "C11", "reduced_vendor_spend": "C12",
    "it_infra_cost_reduction": "C13", "reduced_waste": "C14",
    "license_consolidation": "C15",
    "revenue_faster_ttm": "C17", "sales_productivity": "C18",
    "customer_retention": "C19", "new_ai_enabled_revenue": "C20",
    "avoided_regulatory_fines": "C22", "reduced_fraud_security": "C23",
    "audit_readiness": "C24",
    "employee_experience": "C26", "brand_positioning": "C27",
    "data_monetization": "C28",
})

# Location-Adjusted-only: 4 extra benefit rows (Aggressive case only)
LOC_BENEFITS_EXTRA = FieldMap("📈 Benefits Model", {
    "new_customer_segment_revenue": "C33",
    "long_tail_revenue_uplift": "C34",
    "language_inclusion_retention": "C35",
    "extended_hours_value": "C36",
})

LOC_MARKET_CONFIG = FieldMap("🌍 Market Config", {
    "deployment_market": "C4",            # must match Parameters!B3:B9
    "usd_exchange_rate": "C8",
    "local_monthly_cost_of_role": "C11",
    "primary_language": "C17",             # must match Parameters!B13:B22
    "secondary_language_pct": "C22",
})

ROI_WHATIF_LEVERS = FieldMap("🔀 What-If Scenarios", {
    # (Conservative, Base, Aggressive)
    "benefit_realization_adj_pct": ("C5", "D5", "E5"),
    "cost_overrun_adj_pct":        ("C6", "D6", "E6"),
    "benefit_ramp_y1_pct":         ("C7", "D7", "E7"),
    "benefit_ramp_y2_pct":         ("C8", "D8", "E8"),
    "annual_cost_inflation_pct":   ("C9", "D9", "E9"),
    "discount_rate":               ("C10", "D10", "E10"),
    "risk_contingency_pct":        ("C11", "D11", "E11"),
})

# Estimation Model -----------------------------------------------------------

EST_SETTINGS = FieldMap("SETTINGS", {
    "organisation_name": "C7", "currency_symbol": "C8",
    "working_hours_per_day": "C9", "working_days_per_week": "C10",
    "overhead_burden_pct": "C11", "contingency_reserve_pct": "C12",
})

# Role rate card: role label (col B) -> (daily rate C, allocation % D)
EST_RATE_CARD_ROWS = {
    "ai_ml_lead": 16, "senior_ml_engineer": 17, "data_scientist": 18,
    "data_engineer": 19, "mlops_platform_engineer": 20,
    "integration_backend_developer": 21, "project_programme_manager": 22,
    "qa_test_engineer": 23,
}

EST_PROJECT_SETUP = FieldMap("PROJECT SETUP", {
    "project_name": "C7", "project_code": "C8", "project_sponsor": "C10",
    "estimation_owner": "C11", "estimation_revision": "C13",
    "project_type": "C17", "delivery_methodology": "C18",
    "sprint_length": "C19",
    # 6 phases: name (C), type (D), duration weeks (E), rows 24-29
    "phase_1": ("C24", "D24", "E24"), "phase_2": ("C25", "D25", "E25"),
    "phase_3": ("C26", "D26", "E26"), "phase_4": ("C27", "D27", "E27"),
    "phase_5": ("C28", "D28", "E28"), "phase_6": ("C29", "D29", "E29"),
    # team composition: people (C), allocation (D), rows 33-40, same role
    # order as EST_RATE_CARD_ROWS
    "team_ai_ml_lead": ("C33", "D33"), "team_senior_ml_engineer": ("C34", "D34"),
    "team_data_scientist": ("C35", "D35"), "team_data_engineer": ("C36", "D36"),
    "team_mlops_platform_engineer": ("C37", "D37"),
    "team_integration_backend_developer": ("C38", "D38"),
    "team_project_programme_manager": ("C39", "D39"),
    "team_qa_test_engineer": ("C40", "D40"),
})

# EFFORT EST.: 36 activities across 6 phases, 8 role columns (D..K),
# row ranges per phase: P1 10-15, P2 20-25, P3 30-35, P4 40-45, P5 50-55,
# P6 60-65. Column C = activity name.
EST_EFFORT_PHASE_ROWS = {
    1: range(10, 16), 2: range(20, 26), 3: range(30, 36),
    4: range(40, 46), 5: range(50, 56), 6: range(60, 66),
}
EST_EFFORT_ROLE_COLS = ["D", "E", "F", "G", "H", "I", "J", "K"]  # 8 roles,
# same order as EST_RATE_CARD_ROWS

EST_NON_LINEARITY = FieldMap("NON-LINEARITY", {
    "data_readiness_score": "C7", "model_complexity": "C8",
    "training_iteration_cycles": "C9", "domain_novelty": "C10",
    "infra_deployment_complexity": "C11",
})

# LLM COSTS: up to 10 use-case rows 15-24, cols B(name) C(calls/mo)
# D(input tokens) E(output tokens) F(pricing tier)
EST_LLM_COSTS_ROWS = range(15, 25)


# ---------------------------------------------------------------------------
# Writers — operate on an already-verified, already-copied workbook
# ---------------------------------------------------------------------------

WRITE_COUNT: dict[str, int] = {}


def _num(v):
    """Numbers sent as text ("41400", "12%", "1,250.5") are written as numbers,
    so the workbook's formulas can calculate with them. Other text is unchanged."""
    if isinstance(v, str):
        t = v.strip().replace(",", "")
        pct = t.endswith("%")
        if pct:
            t = t[:-1]
        try:
            n = float(t)
        except ValueError:
            return v
        if pct:
            return n / 100
        return int(n) if n.is_integer() else n
    return v


def _set(ws, addr, value):
    ws[addr] = _num(value)
    WRITE_COUNT[ws.title] = WRITE_COUNT.get(ws.title, 0) + 1


def write_field_map(ws, fmap: FieldMap, values: dict) -> list[str]:
    """Writes values into ws per fmap.cells. values keys must match
    fmap.cells keys. Returns list of warnings for keys not found."""
    warnings = []
    for key, val in values.items():
        if key not in fmap.cells:
            warnings.append(f"Unknown field '{key}' for sheet {fmap.sheet} — skipped.")
            continue
        addr = fmap.cells[key]
        if isinstance(addr, tuple):
            # caller must pass a tuple of same length in val
            if not isinstance(val, (tuple, list)) or len(val) != len(addr):
                warnings.append(f"Value for '{key}' doesn't match expected {len(addr)}-part field — skipped.")
                continue
            for a, v in zip(addr, val):
                _set(ws, a, v)
        else:
            _set(ws, addr, val)
    return warnings


def write_roi_inputs(wb, session: dict) -> list[str]:
    warnings = []
    pc = wb[ROI_PROGRAM_CONFIG.sheet]
    warnings += write_field_map(pc, ROI_PROGRAM_CONFIG, session.get("program_config", {}))
    cm = wb[ROI_COST_MODEL.sheet]
    warnings += write_field_map(cm, ROI_COST_MODEL, session.get("costs", {}))
    bm = wb[ROI_BENEFITS_MODEL.sheet]
    warnings += write_field_map(bm, ROI_BENEFITS_MODEL, session.get("benefits", {}))
    wi = wb[ROI_WHATIF_LEVERS.sheet]
    warnings += write_field_map(wi, ROI_WHATIF_LEVERS, session.get("scenario_levers", {}))
    return warnings


def write_loc_inputs(wb, session: dict) -> list[str]:
    warnings = write_roi_inputs(wb, session)
    bm = wb[LOC_BENEFITS_EXTRA.sheet]
    warnings += write_field_map(bm, LOC_BENEFITS_EXTRA, session.get("benefits_extra", {}))
    mc = wb[LOC_MARKET_CONFIG.sheet]
    # validate market/language against Parameters sheet before writing
    params = wb["Parameters"]
    valid_markets = {params[f"B{r}"].value for r in range(4, 10) if params[f"B{r}"].value}
    valid_languages = {params[f"B{r}"].value for r in range(13, 23) if params[f"B{r}"].value}
    market_cfg = session.get("market_config", {})
    if market_cfg.get("deployment_market") not in valid_markets:
        warnings.append(
            f"deployment_market '{market_cfg.get('deployment_market')}' isn't one of "
            f"the workbook's valid options {sorted(valid_markets)} — left blank."
        )
        market_cfg.pop("deployment_market", None)
    if market_cfg.get("primary_language") not in valid_languages:
        warnings.append(
            f"primary_language '{market_cfg.get('primary_language')}' isn't one of "
            f"the workbook's valid options {sorted(valid_languages)} — left blank."
        )
        market_cfg.pop("primary_language", None)
    warnings += write_field_map(mc, LOC_MARKET_CONFIG, market_cfg)
    return warnings


def write_est_inputs(wb, session: dict) -> list[str]:
    warnings = []
    st = wb[EST_SETTINGS.sheet]
    warnings += write_field_map(st, EST_SETTINGS, session.get("settings", {}))

    # rate card — only overwrite roles the user explicitly chose to override
    # (choice B/C in Step 3); otherwise leave the workbook's own built-in
    # rate card untouched (choice A)
    rate_overrides = session.get("rate_card_overrides", {})
    for role, row in EST_RATE_CARD_ROWS.items():
        if role in rate_overrides:
            _set(st, f"C{row}", rate_overrides[role].get("daily_rate"))
            if "allocation_pct" in rate_overrides[role]:
                _set(st, f"D{row}", rate_overrides[role]["allocation_pct"])

    ps = wb[EST_PROJECT_SETUP.sheet]
    warnings += write_field_map(ps, EST_PROJECT_SETUP, session.get("project_setup", {}))

    ee = wb["EFFORT EST."]
    activities = session.get("effort_activities", {})  # {row: {"name":..., "D":..,...,"K":..}}
    for row_str, act in activities.items():
        row = int(row_str)
        valid_rows = {r for rng in EST_EFFORT_PHASE_ROWS.values() for r in rng}
        if row not in valid_rows:
            warnings.append(f"Effort row {row} is outside the 36 defined activity rows — skipped.")
            continue
        if "name" in act:
            _set(ee, f"C{row}", act["name"])
        for col in EST_EFFORT_ROLE_COLS:
            if col in act:
                _set(ee, f"{col}{row}", act[col])

    nl = wb[EST_NON_LINEARITY.sheet]
    warnings += write_field_map(nl, EST_NON_LINEARITY, session.get("non_linearity", {}))

    lc = wb["LLM COSTS"]
    llm_rows = session.get("llm_cost_rows", {})
    for row_str, rowdata in llm_rows.items():
        row = int(row_str)
        if row not in EST_LLM_COSTS_ROWS:
            warnings.append(f"LLM cost row {row} is outside the 10 defined rows — skipped.")
            continue
        for col, key in zip("BCDEF", ["name", "calls_per_month", "input_tokens", "output_tokens", "pricing_tier"]):
            if key in rowdata:
                _set(lc, f"{col}{row}", rowdata[key])

    return warnings


# ---------------------------------------------------------------------------
# Assumption Register — always produced, standalone-safe
# ---------------------------------------------------------------------------

REGISTER_FIELDS = [
    "ID", "Use case", "Category", "Description", "Low", "Likely", "High",
    "Unit", "Source type", "Source detail", "Confidence", "Owner",
    "Validate by",
]


def write_register_csv(rows: list[dict], out_path: Path) -> None:
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=REGISTER_FIELDS)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in REGISTER_FIELDS})


def write_register_xlsx(rows: list[dict], out_path: Path, logo_path: Path | None = None,
                        attribution: str = "Viksya — viksya.com") -> None:
    """Values-only branded register: banner, logo, disclaimer, table."""
    if openpyxl is None:
        raise RuntimeError("openpyxl not available — use write_register_csv instead.")
    from openpyxl.styles import Alignment, Font, PatternFill
    navy = PatternFill("solid", fgColor="1B2A4A")
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Assumption Register"
    ws.sheet_view.showGridLines = False
    ncol = len(REGISTER_FIELDS)
    for r in (1, 2):
        for c in range(1, ncol + 1):
            ws.cell(r, c).fill = navy
    ws["A1"] = "Assumption Register"
    ws["A1"].font = Font(bold=True, size=14, color="FFFFFF")
    ws["A2"] = "Indicative estimates based on stated assumptions. Not financial advice. Validate with your Finance team."
    ws["A2"].font = Font(size=10, color="DCDDE4")
    ws.row_dimensions[1].height = 30
    if logo_path and Path(logo_path).exists():
        from openpyxl.drawing.image import Image as XLImage
        img = XLImage(str(logo_path))
        ratio = 36 / img.height
        img.height, img.width = 36, int(img.width * ratio)
        ws.add_image(img, f"{openpyxl.utils.get_column_letter(max(ncol - 1, 1))}1")
    for i, h in enumerate(REGISTER_FIELDS, 1):
        c = ws.cell(4, i, h)
        c.font, c.fill = Font(bold=True, color="FFFFFF"), navy
        c.alignment = Alignment(wrap_text=True, vertical="center")
    for r, row in enumerate(rows, 5):
        for i, k in enumerate(REGISTER_FIELDS, 1):
            ws.cell(r, i, row.get(k, "")).alignment = Alignment(wrap_text=True, vertical="top")
    for i, k in enumerate(REGISTER_FIELDS, 1):
        vals = [len(str(row.get(k, ""))) for row in rows] + [len(k)]
        ws.column_dimensions[openpyxl.utils.get_column_letter(i)].width = min(max(max(vals) + 2, 10), 50)
    ws.freeze_panes = "A5"
    n = 5 + len(rows) + 1
    ws.cell(n, 1, f"Values only. Prepared with the Viksya AI Assumption Builder companion skill. {attribution}").font = Font(size=9, italic=True, color="5C5F6E")
    wb.save(out_path)


# ---------------------------------------------------------------------------
# Entry point (illustrative; the skill drives these functions directly
# rather than shelling out, when running inside an agentic harness)
# ---------------------------------------------------------------------------

def main():  # pragma: no cover
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--session", required=True, help="Path to session JSON")
    parser.add_argument("--roi", help="Attached ROI (or Location-Adjusted) workbook copy")
    parser.add_argument("--product", choices=["ROI", "LOC"], default="ROI")
    parser.add_argument("--est", help="Attached Estimation Model workbook copy")
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--accept-differences", action="store_true",
                        help="Proceed with an edited file after the user has been told.")
    parser.add_argument("--logo", default=str(Path(__file__).resolve().parent.parent / "assets" / "viksya-logo.png"))
    parser.add_argument("--attribution", default="Viksya — viksya.com")
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    session = json.loads(Path(args.session).read_text())

    summary = []
    all_warnings = []

    # Assumption Register always gets produced
    rows = session.get("assumption_register_rows", [])
    if openpyxl is not None:
        reg = out_dir / "Assumption_Register.xlsx"
        write_register_xlsx(rows, reg, Path(args.logo), args.attribution)
    else:
        reg = out_dir / "Assumption_Register.csv"
        write_register_csv(rows, reg)
    summary.append(f"Assumption Register: {reg} ({len(rows)} rows)")

    def fill(path_arg, product, writer, out_name):
        if openpyxl is None:
            summary.append(f"[{product}] not written: openpyxl is not installed. Use the paste-ready tables.")
            return
        ok, msg = verify(Path(path_arg), product, args.accept_differences)
        print(f"[{product}] verify: {ok} — {msg}", file=sys.stderr)
        if not ok:
            summary.append(f"[{product}] not written: verification failed: {msg}")
            return
        WRITE_COUNT.clear()
        wb = openpyxl.load_workbook(path_arg)
        warnings = writer(wb, session)
        out = out_dir / out_name
        wb.save(out)
        cells = sum(WRITE_COUNT.values())
        by_sheet = ", ".join(f"{k}: {v}" for k, v in WRITE_COUNT.items()) or "none"
        summary.append(f"[{product}] verified ({msg}). Wrote {cells} input cells ({by_sheet}) to {out}")
        for w in warnings:
            all_warnings.append(f"[{product}] {w}")

    if args.roi:
        fill(args.roi, args.product, write_loc_inputs if args.product == "LOC" else write_roi_inputs,
             f"{args.product}_filled.xlsx")
    if args.est:
        fill(args.est, "EST", write_est_inputs, "EST_filled.xlsx")
    if not args.roi and not args.est:
        summary.append("No workbook attached: Assumption Register only. Use the paste-ready tables for the models.")

    print("assume.build output summary")
    for line in summary:
        print("- " + line)
    print(f"Warnings: {len(all_warnings)}")
    for w in all_warnings:
        print("- " + w)
    print("Next: recalculate each filled workbook in Excel or LibreOffice before reading any result.")


if __name__ == "__main__":  # pragma: no cover
    main()
