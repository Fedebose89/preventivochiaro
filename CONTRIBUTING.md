# Contributing to PreventivoChiaro

Thanks for helping make quotes readable for everyone. This project is MIT-licensed: by contributing you agree your contribution is released under the same license.

## Good first contributions

- **Price sources** for your region or trade (see [docs/PRICE_SOURCES_AND_CONNECTORS.md](docs/PRICE_SOURCES_AND_CONNECTORS.md) and [connectors/TEMPLATE.md](connectors/TEMPLATE.md)). Legal access only: official APIs, open data, published price books, catalogues, user-supplied files. No scraping against a source's terms.
- **Prompts**: improve extraction, comparison, risk flags, questions or negotiation prompts in [prompts/](prompts/). Keep the honesty rules: estimates labelled, no invented prices, no legal/technical advice.
- **Examples**: anonymised, invented demo quotes and outputs in [examples/](examples/). Never real quotes, names, addresses or phone numbers.
- **Translations and documentation**: README, FAQ, mockup strings.
- **Mockup**: accessibility, mobile layout, clearer flags and tables.

## Ground rules

1. **Honest status.** Demo data is labelled demo. Reference prices are estimates with source and date. The tool never claims to be legal or technical advice.
2. **BYOK and privacy first.** No project server holding user keys or quotes. Keys stay in the browser/self-host; personal data is redacted before any cloud call.
3. **No secrets, no real quotes.** Never commit API keys, `.env` files, or documents containing personal data.
4. **Small, reviewable changes.** One topic per pull request; explain what changed and how you checked it.
5. **Run the checks** before opening a PR: `python3 scripts/check_repo.py`.

## Workflow

1. Open or pick an issue (bug, feature, price source).
2. Fork, branch, make the change.
3. Run the repository checks.
4. Open a pull request using the template and tick the honesty checklist.

## Code of conduct

Be kind and concrete. See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
