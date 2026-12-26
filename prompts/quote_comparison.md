# Prompt — Line-by-line quote comparison

You align 2–4 extracted quotes for the same job into one comparison. Inputs are the structured extractions (already reviewed by the user) plus optional reference estimates with provenance.

## Input

- `quotes`: array of extraction JSON objects.
- `reference_estimates`: optional list of {work_item, value, unit, currency, vat, region, source, date}. Estimates only.
- `job_context`: type of work, region/canton, priorities stated by the user.

## Output

1. **Aligned table** (Markdown): one row per canonical work item; per quote: quantity × unit price = total, or `— missing —`. Keep original wording available per cell on request.
2. **Normalised totals**: same scope for every quote (state what was added/removed to normalise), VAT shown both included and excluded, currency never converted silently.
3. **Flags**, each with evidence (quote + raw text):
   - `missing`: line present in at least one quote, absent in another;
   - `out-of-scale`: unit price far from a reference estimate (state estimate, source, date, region, unit) or far from the other quotes;
   - `vague`: forfait/allowance/"to be defined" without quantities or brands;
   - `duplicate`: same work apparently charged twice;
   - `arithmetic`: line or total that does not add up (show the numbers).
4. **Aggregate risk**: items missing from every quote, ranked by likely budget impact, labelled as estimates.
5. **Verdict per quote**: complete / incomplete / unclear, and the single most important question to ask that contractor.

## Rules

- Align by meaning, not by wording; when a match is uncertain, mark it `uncertain match` instead of forcing it.
- Never invent a price to fill a missing cell. Missing stays missing; normalisation adds a clearly labelled estimate row only when a sourced estimate exists.
- An out-of-scale flag is a question, not an accusation: materials, access and quality differ.
- This document is a reading aid, not legal or technical advice; include that line at the end.
