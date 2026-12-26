# Mockup — PreventivoChiaro

Honest status: this folder will contain the **clickable mockup** (`index.html`), exported from the design prototype. It uses invented, clearly labelled demo data — three bathroom-renovation quotes from invented companies — and does **not** read real quotes, ask for real API keys, or send anything anywhere.

Until the export lands here, this README is a placeholder so the repository structure, documentation links and GitHub Pages entry point (root `index.html` redirects to `mockup/`) are already in place.

Once present, try it with no build, no account, no key:

```bash
open mockup/index.html        # macOS — on Linux: xdg-open, on Windows: start
# or serve it:
python3 -m http.server 8080 --directory mockup
# or Docker from the repository root:
docker compose up
```

Flow to click through: connect engine (BYOK, simulated) → upload demo quotes → extraction review → line-by-line comparison → risks and questions → three downloadable documents. Demo companies, prices and clauses are invented; reference prices shown are demo estimates.
