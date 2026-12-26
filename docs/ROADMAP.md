# Roadmap — PreventivoChiaro

Honest status first: **today this is a clickable mockup with labelled demo data**, open prompts, connector contracts, examples and documentation. It does not read real quotes yet.

## Now — mockup and foundations

- [x] Clickable mockup: engine (BYOK) → upload → extraction review → line-by-line comparison → risks/questions → three documents, all with invented demo data.
- [x] Open prompts for extraction, comparison, risks/clauses, questions, negotiation.
- [x] Price-source connector contract and template; demo examples and outputs.
- [x] Bilingual README (EN/IT), MIT license, CI repository checks, GitHub Pages demo.

## MVP — real quotes, your engine

- [ ] Real quote intake: PDF and photo upload, local text extraction, personal-data redaction preview.
- [ ] BYOK calls from the browser: OpenRouter, OpenAI-compatible endpoint, Ollama/LM Studio; key stored locally with delete button and cost estimates.
- [ ] Extraction review screen: every line editable, confidence shown, uncertain items marked.
- [ ] Deterministic comparison core: alignment confirmation, unit normalisation, arithmetic checks, normalised totals, missing-line and vague-wording flags.
- [ ] Three downloadable documents (Markdown/PDF): comparison, questions, negotiation plan.
- [ ] Aggregate risk view: costs missing from every quote.

## Next — sources and staying power

- [ ] First 2–3 legal price sources for Italy / Ticino with full provenance (source, date, region, unit, VAT).
- [ ] Saved comparisons on-device; re-open and update when a contractor replies with a revised quote.
- [ ] Variation tracking during the works: agreed lines vs extras actually charged.
- [ ] Self-host Docker image for the real app; more languages (DE/FR for Switzerland).
- [ ] Accessibility and mobile polish; print-friendly documents.

## Later — only if the core proves useful

- [ ] More trades and countries via community price sources.
- [ ] Optional sharing of an anonymised comparison link (user-generated, no project server holding quotes).
- [ ] Templates library: question lists per trade, maintained by the community.

## Non-goals

Contractor marketplace or ratings, automatic emails, payments/escrow, legal or technical advice, storing user quotes or keys on project infrastructure.
