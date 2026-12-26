# Product spec — PreventivoChiaro

## One-liner

Upload 2–4 trades/construction quotes for the same job, connect your own AI engine (BYOK), and get a line-by-line comparison, questions for each contractor, and a negotiation plan — free and open source.

## Who it is for

- Homeowners comparing renovation quotes (bathroom, kitchen, roof, boiler/heat pump, windows, flooring, painting, electrical, plumbing).
- Small landlords and property managers who receive quotes they cannot verify line by line.
- Anyone who suspects the cheapest total is cheap because lines are missing.

Not for: tender management, quantity surveying, contract law, or replacing a technical inspection. The tool aids reading; it is not legal or technical advice.

## Core flow

1. **Connect engine (BYOK).** OpenRouter, OpenAI-compatible endpoint, local Ollama/LM Studio, or no-key demo. The host never pays user tokens; the key stays in the browser/self-host.
2. **Upload quotes.** PDF or photos of 2–4 quotes for the same job, plus job context: type of work, location (region/canton), surface/quantities if known, constraints (deadline, materials already chosen).
3. **Extraction review.** The engine extracts line items (description, quantity, unit, unit price, total), VAT treatment, payment terms, timeline, warranty, exclusions, validity date. The user corrects before comparing; uncertain extractions are marked, never silently guessed.
4. **Line-by-line comparison.** Lines aligned into one table with normalised units and totals. Flags: missing lines, out-of-scale prices vs declared reference estimates, vague wording, allowances without quantities, duplicated lines, arithmetic errors.
5. **Risks and clauses.** Payment schedule, variations/extras handling, penalties, warranty scope and limits, permits and disposal responsibility, material brands/models unspecified.
6. **Three downloadable documents** (Markdown/PDF): quote comparison, questions for the contractor, negotiation plan.
7. **Aggregate risk view.** Costs missing from every quote, ranked by likely budget impact.

## Output documents

| Document | Contents |
| --- | --- |
| Quote comparison | Aligned table, normalised totals (same scope, VAT in/out), includes/excludes per quote, flags with evidence, verdict per quote |
| Questions for the contractor | Ready-to-send questions grouped by company, each tied to a line/clause, polite and specific |
| Negotiation plan | Where the money is, what to ask to include, what to challenge, walk-away points, paste-ready draft message |

## Honesty rules (product requirements, not marketing)

- Demo data is invented and labelled *demo* everywhere it appears.
- Reference prices are **estimates** shown with source, date, region and unit; a flag means "far from the estimate, ask why", never "this contractor is cheating".
- Extractions show confidence; ambiguous lines stay ambiguous until the user confirms.
- No invented lines, prices, brands or clauses. Every flag cites the quote text it came from.
- Clear disclaimer: not legal or technical advice; verify in writing with the contractor.

## Out of scope (for now)

Automatic emails to contractors, payments, escrow, contractor marketplace or ratings, permit applications, structural/safety assessments, storing quotes on a project server.

## Success criteria for the MVP

A user with three real bathroom quotes can, in under ten minutes, see which lines are missing where, which prices deserve a question, and send each contractor a precise question list — without the project paying for tokens or holding the user's key or documents.
