# Privacy and security

A contractor quote contains your name, your address, your phone number, what rooms your home has and what you can spend. Treat it as sensitive data — the design does.

## Commitments

- **No project server for user data.** The app runs in the browser or self-hosted. Quotes and API keys are not uploaded to infrastructure run by this project.
- **BYOK.** Your key stays in your browser/self-host, with a delete button and spending-cap guidance. See [BYOK_AI_ENGINES.md](BYOK_AI_ENGINES.md).
- **Local-first parsing.** PDF/photo text extraction happens on the device where possible.
- **Redaction before cloud calls.** Names, addresses, phone numbers, emails and tax codes are removed or masked locally before quote text is sent to a cloud model. The model needs lines and amounts, not your identity.
- **Fully local mode.** With Ollama/LM Studio, nothing leaves the machine.
- **Delete everything.** Saved comparisons and settings can be wiped from the device; there is no account to close because there are no accounts.
- **Demo honesty.** The mockup and examples use invented companies and prices, labelled demo. No real quote is ever needed to try the project.

## What the user should still do

- Use a dedicated API key with a spending cap.
- Check the redaction preview before sending a quote to a cloud model, especially scanned documents where OCR may scatter personal data.
- Remember that your chosen AI provider's own privacy policy applies to what you send it; local mode avoids the question entirely.
- Never commit real quotes or keys to this or any repository. `.gitignore` covers `.env` and local data folders, and `scripts/check_repo.py` scans for obvious keys, but the final responsibility is yours.

## Reporting issues

Security problems: see [SECURITY.md](../SECURITY.md). Report privately, without real keys or real quotes attached.
