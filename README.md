# PreventivoChiaro

**Upload the quotes. Bring your own AI engine. See line by line what each contractor is really charging you for.**

[▶ Live demo](https://fedebose89.github.io/preventivochiaro/) · [Leggi in italiano](README.it.md) · [Product spec](docs/PRODUCT_SPEC.md) · [Architecture](docs/ARCHITECTURE.md) · [Roadmap](docs/ROADMAP.md) · [Contributing](CONTRIBUTING.md)

![PreventivoChiaro mockup: choose your own AI engine (BYOK) before uploading quotes](docs/assets/01-connect-ai-engine.png)

*Step 1 of the clickable mockup: you connect **your own** AI engine — OpenRouter, any OpenAI-compatible endpoint, a local Ollama/LM Studio model, or a no-key demo mode. The project never pays for your tokens, and your key never touches a project server.*

> **Honest status:** today this repository contains a **clickable mockup with clearly labelled demo data**, open prompts, price-source connector contracts, examples and full documentation. It does **not** yet read real quotes. Reference prices are **declared estimates** with source and date, never certainties. This tool is **not legal or technical advice**. The real MVP is designed in [docs/ROADMAP.md](docs/ROADMAP.md).

## The problem

You ask three contractors for a bathroom renovation and get three PDFs that cannot be compared: different line items, different units, one includes demolition and disposal, another hides it in a vague "various works", a third prices tiles per square metre without saying which tiles. The cheapest total is often just the quote with the most missing lines — and you find out during the works, when every extra costs more.

## The solution

PreventivoChiaro starts from the quotes you already have:

1. **Connect your AI engine (BYOK).** OpenRouter, your own OpenAI-compatible endpoint, a local model (Ollama / LM Studio), or demo mode without a key.
2. **Upload 2–4 quotes** for the same job (bathroom, roof, boiler, windows, flooring…). Your engine extracts every line item: description, quantity, unit, unit price, total, VAT, payment terms, warranty, timeline. You can correct the extraction before comparing.
3. **Compare line by line.** Lines are aligned across quotes into one table. The app flags **missing lines** (present in one quote, absent in another), **out-of-scale prices** against declared reference estimates, **vague wording** ("various", "to be defined", allowances without quantities) and **ambiguous clauses** (payment schedule, variations, penalties, warranty limits).
4. **Get three downloadable documents:**
   - **Quote comparison** — the aligned table, totals normalised (same scope, VAT in/out), what each quote includes and excludes, verdict per quote.
   - **Questions for the contractor** — a ready-to-send list, grouped by contractor, each question tied to a specific line or clause.
   - **Negotiation plan** — where the money is, what to ask to include, what to challenge, walk-away points, and a draft message you can paste.
5. **See the aggregate risk.** If disposal, permits or electrical work are missing from every quote, the app tells you first: that is the real budget surprise.

![Line-by-line comparison of demo quotes with missing lines and out-of-scale prices flagged](docs/assets/02-quote-comparison.png)

*Step 3: demo quotes aligned line by line. Missing lines and prices far from the reference estimate are flagged instead of hidden in the total.*

![Risks, ambiguous clauses and questions for the contractor](docs/assets/03-risks-questions.png)

*Step 4: risks and ambiguous clauses become concrete questions to send each contractor before signing anything.*

![PreventivoChiaro on mobile](docs/assets/04-mobile.png)

*The mockup is responsive: quotes arrive by email and get read on a phone, so the whole flow works there too.*

## Why BYOK (bring your own key)?

PreventivoChiaro is **free and open source**, and whoever hosts it should not pay for everyone else's AI tokens. So each user connects their own engine:

| Option | Cost for the user | Notes |
| --- | --- | --- |
| OpenRouter | Free models available (`:free`, daily limits) or pay-per-token on your own credits | Easiest start, one account for many models, OAuth or personal API key |
| OpenAI-compatible endpoint | Your provider's pricing | OpenAI, Claude, Gemini, Groq, Mistral, … via base URL + model + key |
| Local model (Ollama / LM Studio) | Zero token cost | Maximum privacy: quotes with your name and address never leave your computer |
| Demo mode | Free, no key | Only to try the mockup with invented data |

Your API key stays **in your browser or in your self-hosted install** — never on a project server. Calls go directly from your browser to your provider where possible. Set a spending cap on your key and check the cost estimate before long generations. Details: [docs/BYOK_AI_ENGINES.md](docs/BYOK_AI_ENGINES.md).

## Try the mockup now

No build, no account, no key:

```bash
git clone https://github.com/Fedebose89/preventivochiaro.git
cd preventivochiaro
# option A: just open the file
open mockup/index.html        # macOS — on Linux: xdg-open, on Windows: start
# option B: serve it locally
python3 -m http.server 8080 --directory mockup
# then visit http://localhost:8080
# option C: Docker
docker compose up             # then visit http://localhost:8080
```

Use the demo quotes (a bathroom renovation, three invented companies) and click through: engine → upload → extraction → comparison → risks → three documents. All companies, prices and clauses are invented and labelled *demo*.

## How it will work (real MVP architecture)

```text
Browser / self-hosted app
  ├─ Quote upload + local text extraction (PDF/photo), personal data redaction
  ├─ Your AI engine (BYOK): OpenRouter · OpenAI-compatible · Ollama/LM Studio
  ├─ Price sources: official price books, regional/cantonal lists, catalogues,
  │  user-supplied files — estimates always labelled with source and date
  ├─ Line alignment: same work, same unit, normalised totals, missing-line flags
  └─ Document generation: comparison · questions · negotiation plan
```

No invented prices: every reference figure keeps its source, date and "estimate" label. No automatic messages to contractors: you review and send everything yourself. Full design: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), [docs/PRICE_SOURCES_AND_CONNECTORS.md](docs/PRICE_SOURCES_AND_CONNECTORS.md), [docs/PRIVACY_AND_SECURITY.md](docs/PRIVACY_AND_SECURITY.md).

## Privacy in one paragraph

A quote contains your name, address and what your home looks like. The design keeps parsing local where possible, removes direct identifiers before sending text to a cloud model, stores the API key only on your device, lets you delete everything, and offers a fully local mode. Read [docs/PRIVACY_AND_SECURITY.md](docs/PRIVACY_AND_SECURITY.md) before trusting any hosted copy — including ours.

## Roadmap

- **Now:** clickable mockup, open prompts, price-source connector contract, examples, docs.
- **MVP:** real quote parsing (PDF/photo), BYOK engine calls from the browser, line alignment, risk flags, three downloadable documents (Markdown/PDF).
- **Next:** 2–3 legal price sources (Italy / Ticino first), saved comparisons, variation tracking during the works, self-host Docker image, translations.

Details and milestones: [docs/ROADMAP.md](docs/ROADMAP.md).

## Contributing — it is genuinely open

Anyone can download, use, modify and redistribute this project under the [MIT License](LICENSE). Contributions are welcome: code, price sources for your region or trade, prompts, translations, documentation, design, testing with real quotes (anonymised).

Start with [CONTRIBUTING.md](CONTRIBUTING.md), pick an issue, or propose a price source with the [price source request template](.github/ISSUE_TEMPLATE/price_source_request.yml). Please read the [Code of Conduct](CODE_OF_CONDUCT.md).

## What MIT means in practice

You may use, copy, modify, merge, publish, distribute, sublicense and even sell copies of this software, including for commercial purposes. The only conditions: keep the copyright notice and the license text in your copies. The software is provided "as is", without warranty.

## Warnings

- **Not legal or technical advice.** Flags and questions are an aid to reading, not a survey, a contract review or a guarantee. For structural, safety or contractual decisions, ask a qualified professional.
- **Reference prices are estimates.** Markets, regions and materials differ; always verify with the contractor in writing.
- **Never commit API keys or real quotes.** Keys belong in your browser or in a local `.env` that git ignores; real quotes contain personal data. See [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE) © 2026 Federico Bosetti. Free as in freedom, and free as in price.
