# FAQ — PreventivoChiaro

## Is it really free? Who pays for the AI?

The software is free and open source (MIT). The AI runs on **your** engine (BYOK): OpenRouter free models, your own provider key, or a local model at zero token cost. Whoever hosts the page does not pay for your tokens, and your key never touches a project server. See [BYOK_AI_ENGINES.md](BYOK_AI_ENGINES.md).

## Does it read my real quotes today?

No. Today there is a clickable mockup with invented, labelled demo data. Real PDF/photo parsing is the MVP in the [roadmap](ROADMAP.md). Anyone claiming otherwise is not describing this project honestly.

## Where do reference prices come from? Are they reliable?

From declared sources only: official price books, regional/cantonal lists, catalogues, open datasets, your own files, or the other uploaded quotes. Every figure is an **estimate** shown with source, date, region and unit. A flag means "far from the estimate, ask why" — markets and materials differ, and the contractor may have a good reason. See [PRICE_SOURCES_AND_CONNECTORS.md](PRICE_SOURCES_AND_CONNECTORS.md).

## Is this legal or technical advice?

No. It is a reading aid: it aligns lines, flags gaps and drafts questions. It does not replace a surveyor, an architect, a lawyer or your own written agreement with the contractor. Verify everything in writing before signing.

## What happens to my quotes and my key?

They stay on your device. Parsing is local-first, personal data is redacted before any cloud model call, the key is stored only in your browser/self-host with a delete button, and a fully local mode (Ollama/LM Studio) sends nothing anywhere. See [PRIVACY_AND_SECURITY.md](PRIVACY_AND_SECURITY.md).

## Which jobs and countries does it cover?

The design is trade-agnostic (bathroom, roof, boiler, windows, flooring…). Italy and Ticino/Switzerland come first for price sources, EUR and CHF kept separate. Community connectors can add regions and trades under the same honesty rules.

## Can I use it commercially or fork it?

Yes. MIT license: use, copy, modify, redistribute, even sell — keep the copyright and license text. Contributions back are welcome but not required.

## How do I contribute a price source?

Open a price source request with source, licence/terms, coverage and update cadence, then follow [connectors/TEMPLATE.md](../connectors/TEMPLATE.md). Legal access only; no scraping against terms.
