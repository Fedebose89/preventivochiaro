# Open prompts

These are the prompts PreventivoChiaro uses with **your** AI engine (BYOK). They are part of the open source project: read them, reuse them, improve them via pull request.

| Prompt | Step | Output |
| --- | --- | --- |
| [quote_extraction.md](quote_extraction.md) | Read one quote | Structured lines, terms, warranty, timeline, with confidence |
| [quote_comparison.md](quote_comparison.md) | Align 2–4 quotes | Aligned table, normalised totals, missing/out-of-scale/vague flags |
| [risk_and_clauses.md](risk_and_clauses.md) | Read the fine print | Clause risks with quoted evidence |
| [questions_for_contractor.md](questions_for_contractor.md) | Document 2 | Ready-to-send questions grouped by company |
| [negotiation_plan.md](negotiation_plan.md) | Document 3 | Where the money is, asks, walk-away points, draft message |

## Shared honesty rules (every prompt)

- Never invent lines, prices, brands, quantities or clauses. If it is not in the quote, say it is missing or unclear.
- Reference prices are estimates: always carry source, date, region and unit; never present them as certainties or accusations.
- Quote the original wording as evidence for every flag.
- Mark uncertainty instead of guessing; the user reviews extraction before comparison.
- This is a reading aid, not legal or technical advice; say so in generated documents.
- Personal data should already be redacted before the prompt runs; if identifiers appear, ignore and do not repeat them.
