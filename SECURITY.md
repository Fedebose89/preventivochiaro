# Security Policy

## Reporting a vulnerability

Please report security issues privately to the maintainer via GitHub (Security tab → "Report a vulnerability" if enabled, otherwise a private message). Do not open a public issue with exploit details, real API keys or real quotes.

## Scope and design commitments

- **BYOK:** user API keys stay in the user's browser or self-hosted install. The project runs no server that receives keys or quotes.
- **No secrets in the repository.** `.env` files, keys and real quotes must never be committed; `.gitignore` and `scripts/check_repo.py` help catch accidents.
- **Demo data only** in the mockup and examples: invented companies, prices and clauses, clearly labelled.
- **Local-first parsing** in the MVP design, with personal-data redaction before any cloud model call. See [docs/PRIVACY_AND_SECURITY.md](docs/PRIVACY_AND_SECURITY.md).

## If you leaked a key

Revoke it immediately at your provider (OpenRouter, OpenAI, …), create a new one with a spending cap, and check your provider usage page. Removing a commit is not enough: treat any pushed key as compromised.
