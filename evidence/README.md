# Sanitized Public Evidence

## December 2026 — SSMM Version 2

[V2 evidence supplement](ssmm-v2/README.md): study scopes, frozen derived
results, verification utility, plotting data and limitations.

## July 2026 — Version 1 (preserved)

`public_results.csv` contains normalized, aggregate results used by the public
archive. It excludes raw timing samples, private paths, host identifiers,
credentials, exact operational configuration, and application source code.

Each row records its timing boundary and disclosure limit. Ratios greater than
one mean the named preferred path was faster under that row's source experiment.
Resident-only and end-to-end workflow figures are intentionally separate.
Cross-project E2A rows preserve the fair-control counterevidence and are not
SSPM performance measurements.

The executable source of record remains private. This directory provides the
sanitized aggregate evidence needed to audit the public claims without exposing
raw operational artifacts or implying public code reproducibility.
