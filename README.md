# assume.build — AI Assumption Builder

Free, LLM-agnostic companion skill from [Viksya](https://viksya.com). Answers
one question: **"We have no data. What do we put in the model?"**

A guided, one-question-at-a-time conversation turns missing finance/
engineering data into a sourced Assumption Register and paste-ready inputs
for three Viksya products:

- **AI ROI Investment Calculator**
- **AI ROI Investment Calculator — Location-Adjusted Edition**
- **AI Project Estimation Model**

It does not produce the ROI verdict or the effort estimate — the paid
workbooks do that. It runs standalone (no purchase required) and, when you
attach and it verifies a purchased workbook, writes the inputs directly
into a copy of it.

## What it is not

- Not a replacement for the paid workbooks' financial logic — it never
  reads, reproduces, or explains a formula.
- Not a verdict generator — it will not tell you whether to invest.
- Not a data store — nothing from your session is kept beyond the
  conversation.

## Prerequisites

- An LLM chat interface: Claude.ai / Claude Code / Cowork, ChatGPT or
  Codex, Gemini, or another platform that can load a `SKILL.md`-style
  instruction file.
- For the filled-workbook output (not required): Python 3 with
  `openpyxl`, and a purchased copy of the relevant Viksya workbook from
  [viksya.com](https://viksya.com).

## Setup

Short version: copy this folder to `.claude/skills/assume-build/` (Claude Code or Cowork), or paste `SKILL.md` into a Project or custom assistant's instructions and add the script and template files as knowledge. Full steps for every platform are in [`docs/SETUP-GUIDE.md`](docs/SETUP-GUIDE.md).

## Usage

See [`docs/USER-GUIDE.md`](docs/USER-GUIDE.md). Allow about 30 to 45 minutes for up to five use cases, or 45 to 60 for six to ten.

## What's in this repo

```
CHANGELOG.md                             Version history
LICENSE                                  Licence
README.md                                This file
SKILL.md                                 Conversational instructions (LLM-agnostic)
assets/viksya-logo.png                   Viksya logo
config/distribution.example.md           Optional purchase link, support contact, attribution
docs/SETUP-GUIDE.md                      Install on each platform, requirements, troubleshooting
docs/USER-GUIDE.md                       What a session looks like, good practice, FAQ
docs/SESSION-FORMAT.md                   Every session JSON key and the workbook cell it writes
examples/sample-session.json             Illustrative session JSON
reference/rate-card.md                   Reference rate card (the Estimation Model's stated defaults)
scripts/build_outputs.py                 Verify, inspect, write, read results, build dashboards
```

No proprietary formula, weighting or calculation logic from any Viksya product is included here.

## Data handling

The skill asks for no personal data and no confidential organisational data, and flags it if volunteered. It stores nothing beyond the session and contacts no service of its own. Your workbook is processed in your own assistant session.

## Related Viksya tools

`roi.build` and `roi.pitch` for the ROI workbooks; `estimate.build` for the Estimation Model. Learn more at [viksya.com](https://viksya.com).

## Support

Issues with this skill: open a GitHub issue in this repo. Questions about the products, licensing or purchases: hello@viksya.com or [viksya.com](https://viksya.com).

## Licence

Free to use and share with attribution. Not for resale or white-label use. See [`LICENSE`](LICENSE).

---
Free companion skill by Viksya (viksya.com). Free to use and share with this notice intact. Not for resale or white-label use.
