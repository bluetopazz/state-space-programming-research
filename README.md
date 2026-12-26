# State-Space Mathematical Methodology (SSMM)

**A public research archive for task-relative state, constructive mathematical
realization, and conditional state-aware execution.**

## Version 2 — The State a Question Needs (December 2026)

State-Space Mathematical Methodology (SSMM) asks what a demanded result needs
to retain, under specified interventions, horizons, precision, and resource
obligations. It uses information-gap bounds, exact fiber conditions, and changes
of representation to search for realizations. State-aware execution is one
part of that broader practice, not an independent guarantee of speed.

- [Read the three-page V2 preprint](papers/state-space-mathematical-methodology-v2.pdf)
- [LaTeX source](papers/state-space-mathematical-methodology-v2.tex)
- [Download the V2 source package](papers/ssmm-v2-source.zip)
- [V2 public evidence supplement: methods, controls, aggregates and negative results](evidence/ssmm-v2/README.md)
- [Download the V2 evidence package](evidence/ssmm-v2/ssmm-v2-evidence.zip)
- [Four-panel empirical evidence](figures/ssmm-v2-evidence.pdf)

The December release integrates established mathematical tools and reports
bounded simulations, CPU experiments, and a single mixed-signal decode result.
It is a preprint, not independent peer review or a universal reduction theorem.
The original July paper and all of its evidence remain intact as Version 1.

## Version 1 — State-Aware Computing (July 2026)

The original archive documents exact modeled reuse, compact counterfactuals,
and explicit locality boundaries.

State-Space Programming Methodology (SSPM) is a restricted state-transition
runtime. It keeps one declared system state resident, applies a local edit,
propagates the complete affected dependency closure, and falls back to full
replay when locality disappears.

> SSPM is a restricted state-transition runtime that shares resident state
> across repeated local interventions, propagates complete declared dependency
> closures, and falls back to full replay when locality disappears. Under its
> declared semantics, incremental execution is from-scratch consistent. Explicit
> state representation is not inherently or uniquely faster: measured gains
> depend on locality, output demand, baseline reuse, and implementation boundaries.

The research contribution is not a claim that every system is linear or that
incremental execution always wins. It is a bounded execution model for repeated
"what changes if this changes?" workloads where state, dependencies, and output
requirements are explicit.

The formal proof models an execution as a time-expanded dependency graph. It
shows by topological induction that complete affected-closure recomputation and
baseline reuse are equal to full replay on demanded outputs under the declared
semantic premises. The result applies to deterministic nonlinear nodes as well
as affine ones; it does not require global linearity.

## Version 1 papers and methods

- [V1 short paper: State-Aware Computing (original PDF)](papers/state-aware-computing.pdf)
- [V1 paper source (original)](papers/STATE_AWARE_COMPUTING.md)
- [Formal semantics and conditional exactness proof](papers/formal-semantics-and-conditional-exactness.pdf)
- [Formal proof source](papers/FORMAL_SEMANTICS_AND_CONDITIONAL_EXACTNESS.md)
- [Canonical claim and conditional exactness boundary](CLAIM.md)
- [Methods and evidence](METHODS_AND_EVIDENCE.md)
- [Claim-by-claim evidence ledger](EVIDENCE_LEDGER.md)
- [Limitations and open work](LIMITATIONS.md)
- [Sanitized aggregate evidence](evidence/public_results.csv)
- Executable research workbench: private implementation source of record

## Version 1 evidence in one view

- Exact reuse held under the declared state and dependency semantics in the
  tested traffic, queue, thermal, and workflow families.
- Compact branching and selective materialization reduced measured cost in
  bounded sparse V12 and V13 rows; the ratios remain in the evidence ledger.
- A fair E2A control reproduced the same adaptive transition work exactly,
  rejecting an intrinsic representation-speed reading.
  See the [E2A correction](https://github.com/bluetopazz/electrons-to-agents-research/blob/main/CORRECTION.md).
- Dense, cold-compilation, materialization-heavy, and several external-backend
  regimes did not support a general speed claim.
- The V13 locality classifier is post-hoc: it uses realized closure after
  compact execution and is not a deployable pre-execution selector.

## Figure atlas

- [State-aware execution model](figures/state-aware-execution.png)
- [Sparse and dense locality boundary](figures/locality-boundary.png)
- [Cross-application evidence](figures/application-evidence.png)
- [End-to-end workflow result](figures/workflow-result.png)

## Methodological extension

- [Governed operational state and safe reuse](research/GOVERNED_OPERATIONAL_STATE.md)

The extension asks what changes when the resident state is an authorized view
rather than one universal state. Its central rule is conservative: policy,
purpose, visibility, and revision belong to the declared execution context.
Changing any of them invalidates reuse outside a newly computed authorized
closure. This is a semantic design consequence of SSPM, not a new performance
or security result.

## Archive boundary

This repository is a curated research surface. It contains writing, figures,
sanitized aggregates, and small paper/figure build utilities, but no underlying
research implementation, raw timing logs, private paths, host identifiers,
credentials, or operational infrastructure.
The executable workbench remains private and is the source of record for tests,
manifests, checksums, raw evidence, failed gates, and implementation history.
This archive publishes the claim boundary, papers, figures, and sanitized
aggregate evidence without representing the implementation as reproducible
public code.

## Status

Public release: SSMM Version 2, December 2026. The July 2026 Version 1 archive
(archive version 3.1) remains unchanged. Its Differential Dataflow, isolated
reproduction, CUDA/Triton, dense V13 coverage, and cold-compilation gates
remain failed, deferred, or incomplete as documented.

## License

Documentation, figures, and sanitized data are released under
[CC BY-NC 4.0](LICENSE.md).
