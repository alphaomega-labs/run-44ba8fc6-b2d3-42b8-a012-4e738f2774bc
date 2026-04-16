# Literature Overview: Neurosymbolic ASP, PASP, and Knowledge Compilation for AutoTW-ASP

## 1) Scope and distillation objective

The collected corpus centers on probabilistic and neurosymbolic Answer Set Programming (ASP), with adjacent evidence from weighted/algebraic model counting and d-DNNF compilation. The synthesis target is narrower than the full corpus: identify what is already established about exact inference tradeoffs, structural complexity, and learning-time constraints, then define the defensible open contribution space for automatic low-treewidth rewriting plus per-instance backend routing in AutoTW-ASP.

Across the PASP and neurosymbolic lineages, the strongest recurring premise is that exact reasoning quality is attractive but computationally brittle when grounding growth or answer-set multiplicity increases. This appears in explicit statements about complexity and scalability in PASP reasoning and learning papers [src_003, src_006, src_008, src_009, src_015, src_033, src_038], and in compilation literature where tractability depends on structural properties of circuits or formulas [src_010, src_011, src_024, src_025, src_026, src_035, src_036, src_037].

## 2) Taxonomy-level synthesis

### A. Core neurosymbolic ASP interfaces and differentiable logic integration

NeurASP-style integration provides the canonical interface between neural perception and ASP constraints [src_019, src_020, src_039]. dPASP and its comprehensive differentiable extension broaden this by explicitly discussing multiple semantics and support for nondeterminism, contradiction, and interval-valued probabilities [src_005, src_018]. Neural-probabilistic ASP variants (SLASH/NPP lineage) claim stronger probabilistic inference expressivity than several prior deep probabilistic programming languages and report tractable-inference-oriented design choices [src_015, src_017, src_033].

Distilled implication: there is established evidence that neurosymbolic ASP systems can combine exact symbolic constraints with learned neural predicates, but no collected source provides an automated, semantics-preserving rewrite layer that directly optimizes graph structure (e.g., treewidth) before selecting an inference backend.

### B. PASP inference semantics, query classes, and decision objectives

The PASP cluster spans credal/distribution semantics, MAP/MPE, statistical statements, and decision-theoretic optimization [src_002, src_003, src_004, src_006, src_007, src_022, src_027, src_028, src_029, src_031]. Key claims include: (i) complexity remains high even in restricted statistical-statement fragments [src_003], (ii) residual-program pruning can accelerate inference by removing irrelevant program parts [src_006], (iii) MAP/MPE tasks can be encoded and solved via multiple ASP or AMC pipelines [src_004, src_027], and (iv) decision-theory variants can be attacked by layered AMC methods with favorable synthetic benchmark behavior [src_002, src_007].

Distilled implication: PASP provides strong formal and algorithmic substrate for exact or credal reasoning, but existing methods are mostly fixed-pipeline approaches rather than dynamic instance-wise switching between enumeration and compilation based on structural predictors.

### C. Parameter learning and optimization under symbolic constraints

Parameter-learning sources propose symbolic-equation extraction followed by constrained optimization or EM variants [src_008, src_013, src_012, src_030]. The constrained-optimization framing and equation extraction patterns are relevant to AutoTW-ASP because they show how symbolic structure can be exploited rather than marginalized during learning.

Distilled implication: there is precedent for optimization-informed symbolic tooling, but not for rewrite-policy learning that predicts backend crossover from structural features such as treewidth, model-count proxies, and reuse ratio.

### D. Knowledge compilation and counting foundations

Compilation-focused sources provide the strongest structural evidence base for why rewriting could matter. d-DNNF-oriented work emphasizes decomposability, determinism, and representation choices as key to tractable counting/inference [src_024, src_025, src_026]. Extended counting settings (2AMC, PWMC, BWMC, WFOMC variants) show that tractability boundaries depend on structural restrictions and algebraic operators [src_032, src_035, src_036, src_037]. Feature-model counting/slicing demonstrates practical reuse value for compiled artifacts and projected compilation strategies [src_010, src_011].

Distilled implication: compilation payoff is highly regime-dependent and benefits from reusable structure; this directly supports the AutoTW-ASP hypothesis that backend selection should be conditioned on structure/reuse signals rather than static policy.

## 3) Cross-paper comparison of equations, assumptions, and claims

### Equation and definition patterns

Several PASP/neurosymbolic papers reuse a common family of probability-over-worlds and answer-set projection definitions, such as world-probability products over probabilistic facts and projected answer sets AS_B(P) [src_006, src_007, src_008, src_009, src_022, src_027, src_028]. Statistical-statement works include aggregate/count forms and constraints that materially shape grounding structure [src_003, src_028, src_031]. Compilation/counting works provide circuit-level semantics, decomposition assumptions, and algebraic structures (semirings/monoids) required for efficient evaluation [src_024, src_025, src_026, src_032, src_035, src_037].

Interpretation for AutoTW-ASP: the mathematical objects already used in-source map naturally onto rewrite-and-route design. Rewrites can target aggregate normalization, decomposition-friendly factorization, and grounding simplification while preserving stable-model semantics. Routing can be parameterized by width-sensitive predictors motivated by decomposition/circuit assumptions.

### Assumption families

A repeated assumption in PASP sources is independence of probabilistic facts under distribution semantics or credal interpretations [src_007, src_009, src_027]. Several methods assume reader familiarity with ASP/logic-programming basics and rely on well-founded or local-provability conditions for algorithmic guarantees [src_003, src_006]. Compilation papers frequently assume specific circuit properties (smooth/decomposable/deterministic), bounded variable dimensions, or constrained variable ordering [src_024, src_025, src_035]. Neural-probabilistic lines often assume i.i.d. data or constrained query forms to keep training and inference tractable [src_015, src_017, src_033, src_034].

Interpretation for AutoTW-ASP: these assumptions define both opportunity and risk. Opportunity arises because explicit assumptions expose rewrite targets and router features. Risk arises because violation of assumption regimes can break expected crossover behavior or invalidate learned routing thresholds.

### Claim-level agreements and divergences

Agreement is strongest on three points. First, exact probabilistic-symbolic inference is computationally difficult at scale [src_003, src_031, src_038]. Second, structural transformations or structural representations can unlock major efficiency gains [src_006, src_010, src_011, src_024, src_025, src_026, src_035]. Third, no single inference strategy dominates every regime; approximate, symbolic, optimization-based, and compilation-based options each win under different conditions [src_004, src_008, src_028, src_032, src_033].

Divergence appears on whether to prioritize exactness guarantees versus scalable approximation, and on which semantics should be primary for practical systems (credal/distribution variants and task-specific encodings) [src_005, src_022, src_028, src_033, src_038]. There is also divergence in reported bottlenecks: some studies emphasize grounding and answer-set enumeration costs [src_006, src_031], while others emphasize circuit construction overhead or representational constraints [src_025, src_026, src_035].

## 4) Consensus map for downstream design

The consensus relevant to AutoTW-ASP can be stated precisely:

1. Structural complexity controls inference practicality. Width/decomposition/circuit constraints consistently predict whether counting/compilation style methods are feasible [src_003, src_010, src_011, src_024, src_035, src_036, src_037].
2. Reuse is a major hidden variable. When compiled artifacts can be reused or sliced/projection can isolate relevant components, amortized gains become plausible [src_010, src_011, src_026, src_032].
3. Exact PASP/neurosymbolic reasoning remains valuable but is fragile under naive scaling, motivating adaptive strategies [src_006, src_009, src_015, src_033, src_038].

These consensus points directly justify the AutoTW-ASP two-part architecture: semantics-preserving rewriting (to move instances into better structural regimes) and dynamic backend routing (to avoid one-size-fits-all inference commitments).

## 5) Contradictions and contested boundaries

### Contradiction A: exactness-first vs approximation-first engineering

One branch pushes exact AMC/ASP formulations for decision/MPE/MAP and credal reasoning [src_002, src_004, src_022, src_027], while another emphasizes approximation or tractable surrogates for practical training throughput [src_028, src_032, src_038]. This is not a logical inconsistency but a methodological contradiction in optimization target. For AutoTW-ASP, this remains extendable if exactness is kept as hard constraint and approximation evidence is only used to inform uncertainty calibration of routing.

### Contradiction B: fixed backend pipelines vs instance-adaptive policy

Most collected systems present a chosen backend stack (enumeration-oriented, compilation-oriented, or optimization-oriented), with comparisons across systems but little evidence of calibrated per-instance switching within a single training loop [src_004, src_006, src_008, src_022, src_033]. AutoTW-ASP depends on this unresolved axis. This contradiction is currently blocking for claims about universal training-time gains; it must be resolved by controlled ablations and crossover calibration artifacts.

### Contradiction C: semantic breadth vs computational tractability

Frameworks that broaden semantics (e.g., nondeterminism, contradiction, interval-valued probabilities, hybrid discrete-continuous variables) increase representational scope [src_005, src_009, src_018] but can intensify computational load and memory pressure [src_009, src_031, src_038]. The contradiction is extendable if the project clearly delineates supported rewrite patterns and fallback rules for low-reuse/high-variance regimes.

## 6) Novelty boundaries and defensible contribution space

Established facts from sources: (i) structural properties govern exact inference cost, (ii) AMC/KC and ASP enumeration have complementary strengths, (iii) PASP/neurosymbolic systems lack robust scalability without structural exploitation [src_003, src_006, src_010, src_011, src_024, src_025, src_033]. Contested facts: the magnitude and stability of gains when moving from manually engineered low-treewidth encodings to automatically generated rewrites is unproven in this corpus; similarly, the reliability of crossover predictors under distribution shift is unproven [src_006, src_010, src_015, src_033].

Open defensible contribution space therefore includes:

- semantics-preserving rewrite libraries specialized for low-treewidth transformations under stable-model semantics;
- per-instance or per-family router models using treewidth/model-count/reuse predictors with uncertainty-aware fallback;
- exactness-preserving benchmark evidence that separates rewrite benefit from routing benefit and from cache/reuse benefit.

A defensible bridge opportunity exists between residual-program pruning and rewrite libraries: residual reduction ideas [src_006] can be reframed as one class of semantics-preserving pre-routing normalization, potentially unifying pruning and low-width rewriting in a shared transformation interface. This bridge is plausible but not settled and requires formal equivalence checks plus empirical deltas.

## 7) Methodological gaps and downstream obligations

The source set leaves several gaps that later phases must close:

1. Formal equivalence obligations for rewrite rules are not supplied by existing papers for the AutoTW-ASP rule inventory. Stable-model-preserving proofs or machine-checked counterexample tests are needed.
2. Router calibration under near-crossover uncertainty is not directly solved in corpus methods. The project must produce confidence-aware decision criteria and error analysis.
3. Dataset-level reproducibility metadata is incomplete because several benchmark links are currently names without canonical URLs. This is operationally nontrivial and must be fixed before final empirical claims.
4. Existing literature often reports synthetic or benchmark-limited wins; cross-dataset generalization under varying structural regimes remains weakly established, so robustness claims must be explicitly tested, not inferred.

## 8) Distilled candidate problem settings

The literature supports at least three concrete settings for AutoTW-ASP.

Setting S1: exact neurosymbolic training with dual backends. Objects include grounded program G, observation o, rewrite set R preserving stable models, router f(o,G) -> {enum, compile}, and cost C(backend | rewritten instance). Constraints include label invariance and exact inference equivalence [src_019, src_033, src_039, src_041, src_042].

Setting S2: PASP decision/MPE/MAP crossover with AMC depth and enumeration baselines. Objects include probabilistic facts, query/decision variables, and optional utility annotations; constraints include credal/distribution semantic coherence and world-probability consistency [src_002, src_004, src_007, src_022, src_027].

Setting S3: compilation reuse-aware workload scheduling. Objects include circuit cache keys, reuse ratio rho, projected variable sets, and decomposition-width proxies; constraints include amortized overhead accounting and fallback when rho is low [src_010, src_011, src_024, src_026, src_032].

## 9) Conclusion for phase handoff

The collected evidence is sufficient to define a rigorous taxonomy and a non-generic open-problem set for AutoTW-ASP. The core novelty is not “using ASP with neural modules” nor “using compilation” in isolation; it is the integrated, semantics-preserving rewrite-and-route loop with explicit crossover uncertainty handling and exactness guarantees. The most important unresolved risk is empirical and methodological: proving that automatic rewrites recover meaningful fractions of manual encoding gains while preserving correctness across diverse structural regimes. Downstream phases should therefore prioritize formal rewrite validity, crossover calibration artifacts, and ablations that isolate rewrite quality, router policy, and cache/reuse effects.
