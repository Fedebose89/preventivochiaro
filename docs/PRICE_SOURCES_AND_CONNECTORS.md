# Price sources and connectors

Reference prices are what turn "this line looks expensive" into a fair question. They are also the easiest place to lie by accident, so the rules are strict.

## What counts as a price source

- **Official price books** (*prezzari*) published by regions, cantons, municipalities or public bodies, where reuse is allowed.
- **Open datasets** with a licence that permits reuse, with attribution where required.
- **Manufacturer / distributor catalogues** accessed through official APIs or published files.
- **User-supplied files**: the user's own price list, a previous invoice, a spreadsheet they maintain.
- **The other quotes themselves**: the cheapest/median line among the uploaded quotes is a reference, labelled as such.

## What does not count

- Scraping a site against its terms of use, bypassing logins, paywalls or rate limits.
- Prices copied from forums or articles without source, date or unit.
- AI-invented "market prices". If there is no source, the app says "no reference available" instead of guessing.

## Provenance on every figure

Each reference estimate must carry: value, unit, currency, VAT included/excluded, region, source name, source date or edition, and the label **estimate**. The UI shows these next to every out-of-scale flag. A flag means "far from this estimate — ask why", never an accusation.

## Connector contract

Connectors live in [connectors/](../connectors/) and follow [connectors/TEMPLATE.md](../connectors/TEMPLATE.md): legal access method, terms/licence link, coverage (region, trades), update cadence, unit/VAT conventions, and a small sample. Propose new sources with the [price source request template](../.github/ISSUE_TEMPLATE/price_source_request.yml).

## Regional reality

Construction prices differ by country, region, city, season and material grade. Italy and Ticino (Switzerland) are the first target areas, with EUR and CHF kept strictly separate — no silent currency conversion inside a comparison. A source that cannot state its region and date is not merged into flags; it can still be shown as background reading, labelled as such.

## Freshness

Sources declare an update cadence; stale figures are downgraded in the UI ("estimate from 2023 — treat with care") rather than silently trusted. Expired price books are labelled expired, like expired quotes.
