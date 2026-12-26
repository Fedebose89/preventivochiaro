#!/usr/bin/env python3
"""Lightweight repository checks for the current (mockup + docs) stage.

Verifies: required files exist, JSON files parse, YAML files parse,
internal Markdown links point to existing files, and no obvious real
API keys are committed.

Known not-yet-present files are allowed and reported as notes, not
errors: the mockup export (mockup/index.html) and the README
screenshots in docs/assets/ arrive after the mockup is built.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REQUIRED = [
    "README.md", "README.it.md", "LICENSE", "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md", "SECURITY.md", "SUPPORT.md", "CHANGELOG.md",
    "CITATION.cff", ".gitignore", ".editorconfig", ".env.example",
    "docker-compose.yml", "index.html", ".nojekyll",
    ".github/dependabot.yml", ".github/workflows/ci.yml",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/feature_request.yml",
    ".github/ISSUE_TEMPLATE/price_source_request.yml",
    ".github/ISSUE_TEMPLATE/config.yml",
    "docs/PRODUCT_SPEC.md", "docs/ARCHITECTURE.md",
    "docs/BYOK_AI_ENGINES.md", "docs/PRICE_SOURCES_AND_CONNECTORS.md",
    "docs/PRIVACY_AND_SECURITY.md", "docs/ROADMAP.md", "docs/FAQ.md",
    "docs/GITHUB_PUBLISHING.md", "mockup/index.html",
    "docs/assets/01-connect-ai-engine.png",
    "docs/assets/02-quote-comparison.png",
    "docs/assets/03-risks-questions.png", "docs/assets/04-mobile.png",
    "prompts/README.md", "prompts/quote_extraction.md",
    "prompts/quote_comparison.md", "prompts/risk_and_clauses.md",
    "prompts/questions_for_contractor.md", "prompts/negotiation_plan.md",
    "connectors/README.md", "connectors/TEMPLATE.md",
    "examples/preventivo-bagno-a.example.json",
    "examples/preventivo-bagno-b.example.json",
    "examples/preventivo-bagno-c.example.json",
    "examples/outputs/confronto-preventivi.example.md",
    "examples/outputs/domande-artigiano.example.md",
    "examples/outputs/piano-negoziazione.example.md",
    "apps/web/README.md", "packages/core/README.md",
    "packages/ai-providers/README.md", "mockup/README.md",
]
PENDING = []
errors = []
notes = []

for rel in REQUIRED:
    if not (ROOT / rel).is_file():
        errors.append(f"missing required file: {rel}")
for rel in PENDING:
    if not (ROOT / rel).is_file():
        notes.append(f"pending (expected later): {rel}")

for path in ROOT.rglob("*.json"):
    if ".git" in path.parts:
        continue
    try:
        json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        errors.append(f"invalid JSON {path.relative_to(ROOT)}: {exc}")

try:
    import yaml
except ImportError:
    yaml = None
if yaml:
    for path in list(ROOT.rglob("*.yml")) + list(ROOT.rglob("*.yaml")) + list(ROOT.rglob("*.cff")):
        if ".git" in path.parts:
            continue
        try:
            yaml.safe_load(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"invalid YAML {path.relative_to(ROOT)}: {exc}")
else:
    notes.append("PyYAML not installed: YAML parse check skipped")

pending_set = {(ROOT / rel).resolve() for rel in PENDING}
link_re = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
for path in ROOT.rglob("*.md"):
    if ".git" in path.parts:
        continue
    text = path.read_text(encoding="utf-8")
    for target in link_re.findall(text):
        target = target.strip().split("#")[0].split(" ")[0]
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        resolved = (path.parent / target).resolve()
        if resolved in pending_set:
            continue
        if not resolved.exists():
            errors.append(f"broken link in {path.relative_to(ROOT)}: {target}")

secret_re = re.compile(r"sk-(or-v1-)?[A-Za-z0-9]{20,}")
for path in ROOT.rglob("*"):
    if not path.is_file() or ".git" in path.parts or path.suffix in {".png", ".jpg", ".zip"}:
        continue
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        continue
    if secret_re.search(text):
        errors.append(f"possible real API key in {path.relative_to(ROOT)}")

for note in notes:
    print(f"NOTE: {note}")
if errors:
    print("FAILED:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("All repository checks passed.")
