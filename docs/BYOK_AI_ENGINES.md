# BYOK AI engines — bring your own key

PreventivoChiaro is free and open source. Whoever hosts it should **not** pay for everyone else's AI tokens, so each user connects their own engine. This is the same model as its sibling project OpenSkillBridge.

## Options

| Option | Cost | Privacy | Notes |
| --- | --- | --- | --- |
| **OpenRouter** (recommended start) | Free `:free` models with daily limits, or pay-per-token on your credits | Quote text goes to the chosen model provider | OAuth or personal API key; one account, many models |
| **OpenAI-compatible endpoint** | Your provider's pricing | Depends on provider | Base URL + model + key; works with OpenAI, Claude, Gemini, Groq, Mistral and compatible gateways |
| **Local model (Ollama / LM Studio)** | Zero token cost | Maximum: nothing leaves your computer | Needs a machine that can run a capable model; extraction quality varies |
| **Demo mode** | Free, no key | Nothing sent anywhere | Invented demo quotes only; for trying the mockup |

## Rules the app follows

- The key is stored **only in your browser or your self-hosted install**, never on a project server. There is a visible button to delete it.
- Calls go **directly from your browser to your provider** where the provider allows it.
- Before long generations the app shows a **cost estimate** (tokens in/out, model price if known).
- You are advised to set a **spending cap** on the key at the provider, and to use a dedicated key for this app.
- Personal data (names, addresses, phone numbers) is **redacted locally** before quote text is sent to a cloud model; amounts and line descriptions are what the model needs.
- Demo mode never asks for, stores or sends a key.

## Choosing a model

Quote extraction and alignment need careful reading of tables and numbers: prefer a strong instruction-following model with a large context window, especially for long quotes with many lines. Small local models can work for short quotes; always review the extraction screen before trusting a comparison.

## Self-hosting

Copy `.env.example` to `.env` for local experiments (placeholders only in the repo). Never commit a real key; if one leaks, revoke it at the provider immediately — see [SECURITY.md](../SECURITY.md).
