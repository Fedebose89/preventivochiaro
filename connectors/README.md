# Price source connectors

Connectors bring reference price **estimates** into PreventivoChiaro from legal, verifiable sources: official price books, regional/cantonal lists, open datasets, manufacturer catalogues, user-supplied files.

Rules in short (full version: [docs/PRICE_SOURCES_AND_CONNECTORS.md](../docs/PRICE_SOURCES_AND_CONNECTORS.md)):

- Legal access only. No scraping against a source's terms, no bypassing logins or paywalls.
- Provenance on every figure: value, unit, currency, VAT mode, region, source, date/edition, "estimate" label.
- Declared update cadence; stale figures are downgraded, not silently trusted.
- EUR and CHF are never mixed or silently converted.

To add a source, open a [price source request](../.github/ISSUE_TEMPLATE/price_source_request.yml) and follow [TEMPLATE.md](TEMPLATE.md). No connectors are bundled yet: the mockup uses invented demo estimates, labelled demo.
