---
name: eu-ai-act-checklist
description: Build an EU AI Act (2024/1689 as amended by 2026/1744) obligations checklist for an AI system. Use when asked about AI Act compliance, high-risk, Annex III, Article 50 transparency, GPAI or application dates. Not legal advice.
---

# EU AI Act checklist

Turns a few answers about an AI system into the list of EU AI Act obligations that apply, with the
date each applies from. Based on Regulation (EU) 2024/1689 as amended by Regulation (EU) 2026/1744.

**This is not legal advice.** Dates last verified against EUR-Lex: 2026-12-01. Always show this
notice and date in the output, and tell the user to check later amendments.

## Workflow

1. Ask the user the questions in [references/questions.md](references/questions.md), in order,
   skipping the ones that do not apply to the role. Do not guess answers.
2. Write the answers as JSON to a temporary file, for example
   `{"role": "provider", "annex_iii_area": "employment"}`.
3. Run `python3 scripts/assess.py ANSWERS.json` (add `--format json` for JSON). It uses only the
   Python standard library and needs no installation.
4. Present the report in the layout of [references/report-format.md](references/report-format.md).
   Keep the notice line and the verification date.
5. Explain each notes entry and list the questions the user could not answer as open points.

## Rules

- The obligations and dates come from [references/obligations-table.md](references/obligations-table.md).
  If the user supplies a later amendment, say that the table predates it rather than editing dates
  silently.
- A prohibited practice ends the assessment: report only Art. 5 and stop.
- Art. 6(3) exception and Art. 27 applicability are legal judgements: record the user's answer
  and recommend counsel.
- Out of scope: legal interpretation of exceptions, sector-specific law, national implementing
  rules, SME simplifications, legacy systems under Art. 111(2), amendments after 2026-12-01.
- Do not invent obligations that are not in the table.
