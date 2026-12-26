# packages/core — comparison core (scaffold)

Honest status: **design only, no code yet.**

This package will hold the deterministic parts of PreventivoChiaro — the parts that must be exact and testable without any AI:

- line-item and quote data model (see [../../docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md)),
- unit normalisation and arithmetic verification (lines, subtotals, VAT),
- normalised totals across quotes with explicit scope adjustments,
- flag rules that do not need a model (missing lines, duplicates, arithmetic errors),
- aggregate risk calculation from labelled estimates.

The AI engine proposes extraction and alignment; this core verifies numbers and refuses to present totals that do not add up.
