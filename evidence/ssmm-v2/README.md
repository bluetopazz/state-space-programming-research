# SSMM v2: public evidence supplement

December 2026. Companion to [State-Space Mathematical Methodology: The State a Question Needs](../../papers/state-space-mathematical-methodology-v2.pdf).

This release contains the derived numerical values used in the paper, the experiment definitions and boundaries, negative results, and the utility that verifies the public tables and recreates Figure 1. It is a curated aggregate disclosure, not a release of the experimental implementation or raw traces. It does not establish independent replication, field safety, accelerator advantage, an optimal universal realization, or independent peer review.

- [Structured results and source fingerprint commitments](results.json)
- [Plotted figure (vector PDF)](../../figures/ssmm-v2-evidence.pdf)
- [Public verification and plotting utility](render_figure.py)
- [Published-file SHA-256 checksums](SHA256SUMS)
- [Version 1 evidence ledger](../../EVIDENCE_LEDGER.md)

The SHA-256 values in `results.json` commit to the frozen input records used to derive the public values. Record labels are deliberately independent of private storage paths. All 53 original figure-input fingerprints were checked against the underlying records before export, and the 48 sealed curtailment instance files were reaggregated. Additional report fingerprints cover supporting results. Fingerprints alone are not full reproducibility: the raw records and underlying research implementation are not distributed here.

## Figure 1: definitions and controls

### (a) Vlasov — terminal information demand

**Evidence class:** linearized one-mode Hermite simulation and linear-program information gap.

The state is a Hermite-moment coefficient vector, with truncation 2,048 and dimensionless mode kλ_D = 0.5. The admissible phase-rotated real-sector coefficients satisfy |b_m| ≤ max(m,1)^(-p). A readout uses a prefix of the present moments (coordinate uncertainty δ = 10^-9). The demanded output is **one terminal** imaginary electric-field quadrature, not all outputs at times up to the terminal horizon.

For each horizon and box exponent, maximize the separation of the terminal output over pairs of admissible inputs compatible with the same prefix record. The threshold is the **full diameter** at most 5% of the largest initial absolute field. Report the minimum tested prefix satisfying this criterion, not the smallest possible encoding or an autonomous rolling state.

| Horizon (plasma time) | p=1 | p=2 |
| ---: | ---: | ---: |
| 2 | 5 | 4 |
| 5 | 12 | 4 |
| 10 | 31 | 2 |
| 20 | 82 | 1 |

The weaker high-moment decay retains distinctions at longer times; damping and the *absolute* terminal tolerance can instead reduce required information for the smoother admitted box. This is not a contradiction of exact all-words-through-horizon partition refinement. It is also not a newly discovered phase-mixing law. A known-answer linear-mode check and a truncation comparison (512 versus 2,048 moments) were performed; random compatible-pair sampling missed large LP witnesses. The separate window-to-moment equivalence gate passed 15 of 20 held cells; it did not establish the proposed universal equivalence.

### (b) Gray-Scott — information, forcing order and precision

**Evidence class:** recorded public numerical simulations with injected feature noise; not physical sensor measurements.

Use [The Well](https://arxiv.org/abs/2412.00568) [Gray-Scott dataset](https://polymathic-ai.org/the_well/datasets/gray_scott_reaction_diffusion/). The mean-rate equation closes instantaneously if the reaction moment R = mean(A B²) is known. It does not close the evolution of R itself. The exact periodic collision in the manuscript separates mixing adequacy from rolling closure.

At each prediction origin, compute R from stored spatial fields and approximate future forcing with a degree-p Newton backward-difference polynomial using only origin and earlier samples. Integrate the known linear mean dynamics against that causal approximation. Inject independent relative noise on the raw R samples at 0, 0.1, 1 or 3 percent. For all four degrees and noise settings, the principal plot uses 2,220 matched origins across 30 recorded trajectories, eight stored frames ahead. For each species, use the raw mean-squared error divided by the persistence baseline's raw mean-squared error and average the two species ratios. Invalid extrapolations remain in those raw errors.

Degree two gives a mean clean ratio 0.03990072098 (A: 0.02093309628, B: 0.05886834568) but 3.18783133171 at 0.1% noise. At 3% the degree-two and degree-three ratios in the frozen JSON are 2834.26571013 and 95900.76350581; the figure uses these unrounded values. Greater polynomial order does not guarantee better finite-horizon accuracy. This is a specific causal forecast under a measured channel, not an autonomous moment-state closure. A fitted adaptive order selector at eight frames and 0.1% noise tied a train-selected fixed order (risk 0.547 vs 0.546), not a universal advantage.

### (c) V12 — execution locality

**Evidence class:** measured local CPU software benchmark of a discrete RC thermal grid. Distinct from Figure 1(d).

The source benchmark retains a baseline trajectory, compares full replay with end-to-end compact replay, and reconstructs the same demanded objective (score-only or winning-state materialization). Both routes use the same float64 semantics and compiled family. Across 25 stratified configurations the protocol uses three warm-ups, 20 measured repetitions per configuration, randomized timing order, and three concurrent independent process sessions. The latter introduce symmetric machine contention; this is not a clean-room throughput or accelerator result.

The public rows contain only normalized mean affected-state fraction, full/compact median latency ratio, and materialization type. The horizontal coordinate is measured **after** realization, so it is not a prospective selector. A ratio above one favors compact execution. The counts are 14 compact wins among 16 rows with affected fraction ≤25%, and no compact wins among nine rows above 25% (including seven dense rows above 50%). Two near-boundary rows just above 25% also favor replay. A separate E2A equal-capability control matched executed transition work exactly: [public E2A correction](https://github.com/bluetopazz/electrons-to-agents-research/blob/main/CORRECTION.md). That is not a V12 control. V1's broad strongest-compiled baseline and cold compilation gates also failed; see the [July paper](../../papers/STATE_AWARE_COMPUTING.md).

### (d) Coupled data-center curtailment — decision scope

**Evidence class:** local coupled-model simulation only. None of this is site measurement, a production certificate, or an engineering deployment.

The test chooses a curtailment promise and supporting action under modeled grid and supply-temperature constraints. Test 48 sealed instances, each with 3,000 reference events per arm; candidate methods share that declared model and observation regime. Mean MW counts refused instances as zero. The reference certificate uses modeled bounds and explicit margins; it is not ground truth beyond the simulator.

| Arm | Mean selected MW | Grid violations | Thermal violations | Mean CPU (s) |
| --- | ---: | ---: | ---: | ---: |
| Coarse | 7.321 | 0 | 0 | 0.41 |
| Saturation certificate | 8.508 | 0 | 0 | ~0.00 |
| Development-selected fixed set | 10.076 | 0 | 0 | 2.34 |
| Decision-driven refinement | 10.581 | 0 | 0 | 3.47 |
| Full-state certificate | 10.600 | 0 | 0 | 4.34 |
| Uncertified scenario MPC | 11.105 | 46,386 | 0 | 6.08 |

The plot intentionally includes only the five certified-design arms; the uncertified scenario MPC value is a promise, not a certified quantity. All five have zero observed grid and thermal violations in these 144,000 events per arm. The MPC comparator uses four candidates and 100 sampled futures per candidate with an empirical quantile, without the observation-error margins or staging enclosure used by the certificates; 32.2% of events and 27 of 48 instances violated its grid promise. This is a limited practice baseline, not a verdict against all MPC.

Refinement chooses more detailed representations when the current uncertainty could change the decision. The fixed medium comparator was chosen on development data under a budget of at most 1.1 times refinement's development CPU; the observed sealed runtimes are not equal. Refinement's mean advantage is 0.5058 MW; it won in all 25 untied sealed instances. It recovered 99.83% of the reference mean certified MW. In a post-hoc fixed-set sweep, one fixed representation reached 10.580 MW, nearly indistinguishable from refinement's 10.581 MW; its CPU estimate was 4.11 s versus measured 3.47 s for refinement. Thus adaptation offers limited extra decision quality over a well-chosen set here.

**Retained failure:** two other fixed sets with no staging lease each accepted a thermally infeasible action on the same sealed instance (one event in 3,000, peak supply 32.78 °C versus a 32 °C limit). This does not contradict the zero-event result of the five primary plotted arms, but it invalidates those alternative enclosures. The refinement arm's worst supply temperature was 30.93 °C, so its thermal condition did not bind. The reported event counts therefore establish neither universal certificate validity nor operational safety.

## Supporting results

| Study | Public result | Boundary |
| --- | --- | --- |
| Shared-coordinate robust ranking | 1,600 synthetic cases; 693 exact-oracle winners. Separate intervals / independent feature boxes / shared-factor bounds certified 34 / 182 / 626 respectively, with no false winners. | Exact joint oracle returns 693 by definition. Stipulated common uncertainty, not a field or speed result. |
| Numerical-operation campaign | 20 families, 2,000 scoped confirmations, including repeated deterministic fixtures. | Not 2,000 independent workloads. |
| Constrained two-point transport | Fixed row marginals (0.2,0.8), column marginals (0.7,0.3), symmetric off-diagonal unit cost. In 30 paired timed repeats at regularization 10^-4, reduced-coordinate route passed all quality gates; in-house log-Sinkhorn exhausted its iteration budget in all 30. | One fixed case per regularization, not 30 independent inputs. At 0.1 the reduced route was slower; no comparison with the strongest external library. |
| Single mixed-signal decode | One high-margin language-model position matched reference top-1; 32/32 blocks and 21/21 recurrence checks within their specified bands, 3.32 hours board time. | Host assistance including exp; one frozen per-operation gate failed (0.47% vs 0.15% bias band). One position only; no full-model throughput or energy comparison. |
| State-map predictions | 38 maps; six runs scored 35 predictions: 12 full, 11 partial, 12 fail. Eight full passes came from one run; four of 27 elsewhere passed fully. | Heterogeneous, non-independent gates; predicted sizes were especially fragile. |

## Cross-physics and replay

The clean held-trajectory comparison uses a target-wise training-variance-normalized MSE, weighted equally across the held trajectories. Model comparisons use matched effective degrees of freedom. These are specific released *data sources*, not independent physical experiments.

| Source | Trajectory IDs | Horizon (stored frames) | Present NMSE | History NMSE | Rich present NMSE |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rayleigh-Bénard | 20 | 1 | 1.13124 | 0.86158 | 1.02473 |
| Gray-Scott | 30 | 1 | 0.05524 | 0.06613 | 0.00257 |
| Viscoelastic v2 | 15 | 1 | 0.34944 | 0.26958 | 0.29530 |
| Acoustic scattering | 24 | 1 | 0.09782 | 0.10246 | 0.04515 |
| DYNASTY temperature | 60 | 0 | 0.04686 | 0.02663 | 0.00493 |
| MSFR temperature POD | 21 | 0 | 0.26759 | 0.23325 | 0.01243 |

Source provenance: [The Well datasets](https://polymathic-ai.org/the_well/datasets_overview/) and [NuSHRED published data](https://doi.org/10.5281/zenodo.21835412) ([author repository](https://github.com/ERMETE-Lab/NuSHRED)). The latter two tasks are masked contemporaneous temperature-coordinate reconstructions, not time forecasts, sensor placement recommendations, kinetics, reactor-control models, or safety assessments. Only aggregate errors are released.

In Rayleigh-Bénard the history gain against present-only fell from 23.8% at one frame to a 13.7% increase in error at eight frames. Some history and nonlinear controls do not reproduce the observed short-horizon benefit. Dependence on task and model family matters. Four Well families (not the two thermal-coordinate tasks) had 220 benchmark cells replayed with the same code and input data on a second machine. There were zero out-of-tolerance differences over 30,465 numeric values (relative 10^-7 and absolute 10^-9) and zero mismatched labels among 660. It was cross-machine numeric reproduction, not new independent observations or independent implementation.

## Recreate the public figure and preprint

From the repository root:

~~~sh
python3 evidence/ssmm-v2/render_figure.py --verify-only
shasum -a 256 -c evidence/ssmm-v2/SHA256SUMS
python3 -m pip install -r evidence/ssmm-v2/requirements.txt
python3 evidence/ssmm-v2/render_figure.py --png figures/ssmm-v2-evidence.png
bash tools/build_ssmm_v2.sh
~~~

The verify-only path uses Python's standard library. Plotting requires Matplotlib. PDF font/rendering metadata can vary. The source fingerprint commitments and published file checksums identify the inputs and release files; reproducing the plots does not rerun the studies.

All original text, figures and released aggregates follow the repository's [license](../../LICENSE.md); linked third-party material retains its own terms. No third-party raw data, private notebooks, operational records, host identifiers or underlying research code are bundled.
