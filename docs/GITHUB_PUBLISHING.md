# Publishing PreventivoChiaro on GitHub

Maintainer checklist for the first public release. Repository: `Fedebose89/preventivochiaro`, public, MIT.

## Before publishing

- [ ] Mockup exported to `mockup/index.html` and clicked through end to end (demo data labelled).
- [ ] Screenshots in `docs/assets/`: `01-connect-ai-engine.png`, `02-quote-comparison.png`, `03-risks-questions.png`, `04-mobile.png`; README captions match what they show.
- [ ] `python3 scripts/check_repo.py` passes; no real keys, quotes or personal data anywhere.
- [ ] License decision confirmed: MIT (maximum openness) vs AGPL (force downstream sharing). Files currently say MIT.

## Create and push

- [ ] Create public repository `preventivochiaro` without initial README/license (this repo already has them).
- [ ] Description: `Open source BYOK mini web app: upload trades/construction quotes, connect your own AI engine, compare line by line and get a comparison, questions for the contractor and a negotiation plan. Free, privacy-first.`
- [ ] Topics: `open-source`, `quote-comparison`, `construction`, `renovation`, `byok`, `openrouter`, `ollama`, `privacy-first`, `italy`, `ticino`.
- [ ] Push all files including `.github/`; verify README renders with screenshots and GitHub detects the MIT license.
- [ ] Confirm CI (repository checks) completes successfully; check Dependabot runs are green.

## Demo and profile

- [ ] Enable GitHub Pages: deploy from branch `main`, folder `/ (root)`; root `index.html` redirects to `mockup/`.
- [ ] Verify https://fedebose89.github.io/preventivochiaro/ loads the clickable demo.
- [ ] Set the Pages URL as the repository website; pin the repository on the profile.

## Launch

- [ ] LinkedIn post in the maintainer's usual style: direct hook, short paragraphs, honest status, demo + repository links, screenshot attached.
- [ ] Watch issues for the first price-source proposals and anonymised real-world feedback.
