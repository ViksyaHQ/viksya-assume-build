# Setup Guide

The skill is plain markdown plus a Python script and templates. There is nothing to build. Pick your platform below.

Your purchased workbooks are optional. Without them the skill still runs and gives you the register and paste-ready tables. Products: AI ROI Investment Calculator, its Location-Adjusted Edition, and the AI Project Estimation Model, from [viksya.com](https://viksya.com).

## Claude Code / Claude Cowork (recommended)

1. Copy this whole folder to:
   - `.claude/skills/assume-build/` in your project, or
   - `~/.claude/skills/assume-build/` for all projects.
2. Start a session and say something like *"run the AI Assumption Builder"*, *"help me build assumptions for an AI business case"*, *"we have no data for the ROI model"*.
3. Answer the questions. Attach a purchased workbook only if you want a filled copy.

## Claude.ai (Projects)

1. Create a Project, for example "AI Assumption Builder".
2. Paste the full text of `SKILL.md` into the Project's custom instructions.
3. Add `scripts/build_outputs.py`, `reference/rate-card.md`, `assets/viksya-logo.png` to the Project knowledge.
4. In a project chat, ask for the session. Attach workbooks only if you want filled copies.

## ChatGPT / Codex (OpenAI)

Option A: create a Project, paste `SKILL.md` into its instructions, and upload `scripts/build_outputs.py`, `reference/rate-card.md`, `assets/viksya-logo.png` as project files.

Option B: create a Custom GPT, paste `SKILL.md` into Instructions, upload the other files as Knowledge, and enable **Code Interpreter & Data Analysis**.

## Gemini (Google)

1. Create a Gem and paste `SKILL.md` as its instructions.
2. Attach `scripts/build_outputs.py`, `reference/rate-card.md`, `assets/viksya-logo.png` as reference files in the conversation, together with any workbook.
3. Use Gemini's code execution where available.

## Any other LLM assistant

Paste `SKILL.md` into the assistant's system or custom instructions and provide the script and template files alongside your workbook. Minimum requirements are in the table below.

## Install paths at a glance

| Platform | Where it goes |
|---|---|
| Claude Code / Cowork, one project | `.claude/skills/assume-build/` |
| Claude Code / Cowork, all projects | `~/.claude/skills/assume-build/` |
| Claude.ai | A Project: `SKILL.md` as instructions, other files as knowledge |
| ChatGPT | A Project or Custom GPT: `SKILL.md` as instructions, other files as knowledge |
| Gemini | A Gem: `SKILL.md` as instructions |

## Requirements

| Capability | Needed for |
|---|---|
| None beyond text | The interview, the register as CSV text and paste-ready tables |
| Python 3 + `openpyxl` | Branded register and filled workbook copies (optional) |

## What the skill reads and writes

| Reads | Used for |
|---|---|
| Your answers in the conversation | Use cases, benefit and cost estimates with their sources and confidence. |
| Your purchased workbooks (optional .xlsx) | If attached and verified, the skill writes inputs into a copy. Otherwise it gives paste-ready tables. |

| Writes | What it is |
|---|---|
| `Assumption_Register.xlsx` (or `.csv`) | Branded, values-only register: one row per assumption with source, confidence, owner and validate-by. |
| Paste-ready input tables | For each product you named, matching the workbook's input structure. |
| `<product>_filled.xlsx` | Only for products you attached and that verified. Formulas intact. |
| One-page summary | In the conversation. |

The skill never stores anything beyond the session and never contacts any service of its own. Formulas, weightings and calculation logic stay in your purchased workbook. This skill never reads, reproduces or explains them.

## Platforms that need single-line JSON frontmatter

Some agent runners (for example OpenClaw-style runners) expect a single-line JSON metadata block instead of YAML frontmatter. Replace the frontmatter at the top of `SKILL.md` with:

```json
{"name": "assume.build", "version": "1.1.1", "description": "Turns missing data into a sourced Assumption Register and paste-ready inputs for Viksya's ROI and Estimation workbooks.", "author": "Viksya (viksya.com / HV Digi Media)", "license": "Free to use and share with attribution. Not for resale or white-label use."}
```

Keep the body unchanged.

## Optional distribution settings

Copy `config/distribution.example.md` to `config/distribution.md` to set a purchase link, support contact and attribution line. Nothing in the skill depends on how you distribute it. If a value is empty, the skill refers users to viksya.com and never invents a link.

## Troubleshooting

| Symptom | What to do |
|---|---|
| Verification fails on a genuine file | Attach the original .xlsx. The skill then continues with paste-ready tables for that product. Email hello@viksya.com if it persists. |
| No code execution on my platform | You still get the interview, the register as CSV text, and paste-ready tables. |

---
Free companion skill by Viksya (viksya.com). Free to use and share with this notice intact. Not for resale or white-label use.
