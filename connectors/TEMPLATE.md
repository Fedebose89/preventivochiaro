# Connector template — <source name>

Copy this file to `connectors/<source-slug>.md` and fill every section. A connector without provenance or legal basis will not be merged.

## Source

- **Name:**
- **Publisher / owner:**
- **URL:**
- **Type:** official price book | open dataset | catalogue/API | user-supplied file | other

## Legal basis

- **Terms / licence:** link, and the clause that allows automated access and reuse.
- **Attribution required:** yes/no, exact wording.
- **Rate limits / access rules:**
- **Redistribution:** may figures be shown in the app? Cached? For how long?

## Coverage

- **Country / region / canton:**
- **Trades covered:** demolition, plumbing, electrical, tiling, fixtures, painting, roofing, windows, other.
- **Currency:** EUR | CHF | other. **VAT:** included | excluded | both stated.
- **Units:** m², ml, piece, hour, forfait — and any conversion rules.

## Data shape

Each record the connector emits:

```json
{
  "work_item": "canonical description",
  "value": 0.0,
  "unit": "m2",
  "currency": "EUR",
  "vat_included": false,
  "region": "IT-Lombardia",
  "source": "source name",
  "source_date": "2026-01-01",
  "estimate": true
}
```

## Freshness

- **Update cadence:** monthly | yearly | per edition.
- **How staleness is detected:** edition date, feed timestamp, manual review.
- **Expiry behaviour:** figures older than X are downgraded/removed.

## Sample

Paste 3–5 real records (figures only, no personal data) and show how they map to canonical work items.

## Maintainer

- **GitHub handle:**
- **Review commitment:** how often you will check the source still works and its terms still allow use.
