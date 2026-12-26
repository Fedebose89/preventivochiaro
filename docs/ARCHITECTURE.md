# Architecture — PreventivoChiaro

## Principles

1. **BYOK, no project server for user data.** The app runs in the browser or self-hosted. API keys and quotes never transit a project backend.
2. **Local-first parsing.** Text extraction (PDF/photo OCR) happens on the device where possible; direct identifiers are redacted before any cloud model call.
3. **Estimates with provenance.** Every reference price carries source, date, region, unit and an "estimate" label.
4. **Evidence over vibes.** Every flag cites the extracted line or clause it came from; the user can always see the original text.
5. **Honest status.** Mockup/demo today; real parsing is the MVP. The UI says so.

## Components

```text
Browser / self-hosted app (apps/web)
  ├─ Engine settings (BYOK) ─────── packages/ai-providers
  │    OpenRouter · OpenAI-compatible · Ollama/LM Studio · demo
  ├─ Quote intake
  │    PDF/photo upload → local text extraction → redaction
  ├─ Extraction (user's engine, prompts/quote_extraction.md)
  │    line items, terms, warranty, timeline → user review/correction
  ├─ Comparison core ────────────── packages/core
  │    line alignment, unit normalisation, totals, flags, aggregate risk
  ├─ Price sources ──────────────── connectors/
  │    price books, regional/cantonal lists, catalogues, user files
  └─ Document generation (prompts/)
       comparison · questions · negotiation plan → Markdown/PDF download
```

## Data model (sketch)

- `Quote`: company (as written), date, validity, currency, VAT mode, lines[], terms{payments, timeline, warranty, exclusions}, source file reference (local only).
- `LineItem`: description, quantity, unit, unitPrice, total, category (demolition, plumbing, electrical, tiling, fixtures, disposal, permits, other), confidence, rawText.
- `AlignedRow`: canonical work item, per-quote line or `missing`, reference estimate {value, source, date, region}, flags[].
- `Flag`: type (missing, out-of-scale, vague, duplicate, arithmetic, clause), severity, evidence (quote + raw text), suggested question.

## Alignment approach

The user's engine proposes the alignment using the open prompts; deterministic code in `packages/core` verifies arithmetic, units and totals, and refuses to present a total that does not add up. The user confirms uncertain matches. This split keeps the AI where it is strong (language) and code where it must be exact (numbers).

## Price sources

Connectors implement the contract in [connectors/TEMPLATE.md](../connectors/TEMPLATE.md): legal access only, provenance on every figure, update cadence, VAT and unit conventions declared. See [PRICE_SOURCES_AND_CONNECTORS.md](PRICE_SOURCES_AND_CONNECTORS.md).

## Deployment

- **Demo/mockup:** static files, GitHub Pages (`index.html` redirects to `mockup/`), or `docker compose up` locally.
- **MVP:** static web app calling the user's provider directly from the browser; optional self-host Docker image. No accounts, no project database.
- **Local mode:** Ollama/LM Studio endpoint; nothing leaves the machine.

## Security notes

Keys in browser storage only, with a delete button and spending-cap guidance; redaction before cloud calls; no analytics on quote content. Full notes: [PRIVACY_AND_SECURITY.md](PRIVACY_AND_SECURITY.md) and [SECURITY.md](../SECURITY.md).
