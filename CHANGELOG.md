# Changelog

All notable changes to this skill are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/) and
[Semantic Versioning](https://semver.org/).

## [1.2.0] — 2026-12-21

### Added
- `reference/rate-card.md` section A2: business-role hourly rates for the United States (support, operations, finance, legal, HR, sales, marketing, management) from BLS Occupational Employment and Wage Statistics, May 2025, with a loaded figure at +25% overhead. Other countries go through the user's own rates or a sourced lookup.
- Section E: the workbooks' own default values (inflation 3%, risk contingency 10%, change-management buffer 15%, ramp 40% / 80% / 100%, What-If levers, overhead 25%, estimation contingency 15%, 8 hours × 5 days) and a 46-week working year.
- Section F: how to convert months to full adoption into Year-1 and Year-2 ramp, with a table, and how to combine use cases into the single programme ramp.
- `docs/SESSION-FORMAT.md`: every session JSON key and the cell it writes, generated from the script.
- The script prints a summary on completion: files written, input cells written per sheet, warnings.

### Changed
- Step 3: role, location, rate and months to adoption are confirmed for all use cases in one table instead of two questions per use case. Inflation and both buffers are confirmed together in Step 5. Time estimate: 30–45 minutes for up to five use cases, 45–60 for six to ten.
- Step 4: how to enter a recurring cost that starts partway through the horizon or changes over time.

### Fixed
- Amounts sent as text (for example "41400" or "12%") were written into the workbook as text, which formulas do not add up. They are now written as numbers. The sample session uses numbers.
- ROI Calculator v1.1 files failed verification because Program Config C28 (Composite Risk Score) is a typed value in the shipped workbook, not a formula. It is no longer checked for the standard edition; the Location-Adjusted Edition still is.

## [1.1.2] — 2026-12-21

### Fixed
- `reference/rate-card.md`: removed two internal authoring notes that had been published. The rate-card disclosure instruction and the time-saved section now give neutral guidance: Viksya defaults are disclosed as such, and a user's own sourced figure is recorded as `Benchmark` with source and date.

## [1.1.1] — 2026-12-19

### Changed
- SKILL.md frontmatter made compliant with the Agent Skills specification: `name` is now the folder name (lowercase and hyphens only); `version`, `author` and the display name (for example `roi.build`) moved under `metadata`. Behaviour is unchanged.
- Skill name set to `assume.build` in SKILL.md, matching the locked naming taxonomy and the other companion skills. "AI Assumption Builder" stays as the readable title.
- Install folder renamed to `assume-build`.

## [1.1.0] — 2026-12-18

### Added
- Assumption Register is now branded (banner, logo, disclaimer) and values only.
- Edited-file choice (`--accept-differences`); a Location-Adjusted file attached as the standard ROI Calculator is now detected.
- Question template with a position marker, evidence and pause and resume. `examples/sample-session.json`.
- `config/distribution.example.md`, logo asset, related-tools note.
- Corrected the Cost Model line count to 19.
- `docs/SETUP-GUIDE.md` and `docs/USER-GUIDE.md` replace `setup-claude.md` and `setup-other-platforms.md`.

### Changed
- Packaging aligned with the AI Readiness Assessment skill: setup, user and embed guides, templates, sample sessions, file table, data-handling and related-tools sections.

## [1.0.0] — 2026-12-18

### Added
- Initial release.
- Guided interview (Steps 0–7 in `SKILL.md`): engagement settings, use
  cases, benefit estimates (low/likely/high), cost estimates, shared
  financial settings, review, outputs.
- Per-product soft purchase-verification (ROI, Location-Adjusted Edition,
  Estimation Model): asks ownership, verifies an attached file's sheet
  structure and key formula sentinels before writing into it; never
  blocks — falls back to standalone paste-ready output per product.
- Field mapping (`scripts/build_outputs.py`) for:
  - AI ROI Investment Calculator v1.1
  - AI ROI Investment Calculator — Location-Adjusted Edition v2.0
  - AI Project Estimation Model v1.0
- Reference rate card (`reference/rate-card.md`) seeded from the
  Estimation Model's own built-in role rate card and LLM pricing tiers,
  shown to the user before every role/location cost question, with a
  three-way choice: use as-is, user-supplied, or live sourced lookup.
- Assumption Register output (.xlsx or .csv fallback).
- Plausibility checks (time-saved %, hours/week, team-size ceiling,
  payback period, single-use-case benefit concentration).

### Known limitations
- Field mapping is pinned to the exact workbook versions above. A future
  Viksya release that changes tab names or input-cell addresses will be
  caught by `verify()` (it will refuse to write and ask the user how to
  proceed) rather than writing into the wrong cell — but the mapping
  itself will need updating in a follow-up release.
- Benchmark table (`reference/rate-card.md`, section D) has no sourced
  public benchmark for time-saved-% by task type as of this release —
  flagged as "Consultant judgement," not "Benchmark," until a better
  source is found.
