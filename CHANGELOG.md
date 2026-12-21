# Changelog

All notable changes to this skill are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/) and
[Semantic Versioning](https://semver.org/).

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
