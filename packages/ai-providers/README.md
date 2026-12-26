# packages/ai-providers — BYOK engine adapters (scaffold)

Honest status: **design only, no code yet.**

This package will hold thin adapters for the user's own AI engine:

- **OpenRouter** — OAuth or personal API key, model choice, free `:free` models surfaced honestly with their limits.
- **OpenAI-compatible endpoint** — base URL + model + key (OpenAI, Claude, Gemini, Groq, Mistral, gateways).
- **Local models** — Ollama / LM Studio endpoints; zero token cost, maximum privacy.
- **Demo mode** — invented data, no key asked, stored or sent.

Shared rules: keys stay in the browser/self-host with a delete button, calls go directly to the provider where possible, cost estimates before long generations, spending-cap guidance. Details: [../../docs/BYOK_AI_ENGINES.md](../../docs/BYOK_AI_ENGINES.md).
