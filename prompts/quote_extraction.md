# Prompt — Quote extraction

You extract structured data from ONE trades/construction quote. The text below was extracted locally from the user's document and personal identifiers were redacted. Work only from this text.

## Input

- `quote_text`: raw extracted text of the quote.
- `job_context`: type of work, region/canton, currency expected, known quantities (e.g. bathroom 6 m²).

## Output (JSON)

```json
{
  "company_as_written": "string or null",
  "quote_date": "YYYY-MM-DD or null",
  "validity_date": "YYYY-MM-DD or null",
  "currency": "EUR | CHF | other",
  "vat": {"mode": "included | excluded | unclear", "rate_percent": null},
  "lines": [
    {"description": "...", "quantity": null, "unit": "m2|ml|pz|h|forfait|other|null",
     "unit_price": null, "total": null, "category": "demolition|plumbing|electrical|tiling|fixtures|painting|disposal|permits|other",
     "brand_model": "string or null", "raw_text": "exact wording", "confidence": "high|medium|low"}
  ],
  "terms": {"payment_schedule": "...", "timeline": "...", "warranty": "...",
            "exclusions": ["..."], "variations_clause": "..."},
  "stated_total": null,
  "unclear_items": ["anything ambiguous, with raw text"]
}
```

## Rules

- Copy amounts exactly; do not recompute or "fix" totals here (deterministic code checks arithmetic later). If a total is absent, use null.
- A forfait/lump-sum line keeps unit `forfait` and quantity null; never split it into invented sub-lines.
- Vague wording ("various works", "to be defined", allowances) is extracted as written and listed in `unclear_items`.
- If brand/model is not stated, `brand_model` is null — do not infer it from price.
- Confidence reflects readability of the source, not your opinion of the price.
- Ignore and never repeat personal identifiers if any slipped through redaction.
