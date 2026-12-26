# apps/web — web application (scaffold)

Honest status: **no real app code here yet.** Today the product is the clickable mockup in [../../mockup/](../../mockup/) with labelled demo data.

This folder will hold the MVP web app: a static, browser-first application that

- connects the user's own AI engine (BYOK — see [../../docs/BYOK_AI_ENGINES.md](../../docs/BYOK_AI_ENGINES.md)),
- parses quotes locally with personal-data redaction,
- aligns lines and flags risks using [../../packages/core/](../../packages/core/),
- generates the three downloadable documents.

No project backend holds user keys or quotes. Architecture: [../../docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md). Roadmap: [../../docs/ROADMAP.md](../../docs/ROADMAP.md).
