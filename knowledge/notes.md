# Knowledge Notes

## Scope
This synthesis covers neurosymbolic ASP, probabilistic answer set programming, model counting, and knowledge compilation sources relevant to AutoTW-ASP.

## Cross-Source Synthesis
- Enumeration-vs-compilation tradeoffs recur across ASP and model counting literature; key crossover drivers are structure reuse, decomposition width, and model-count growth.
- Probabilistic ASP works provide parameter-learning and credal semantics machinery that can inform router uncertainty handling and exactness guarantees.
- Knowledge compilation works stress width-sensitive complexity and d-DNNF reuse, matching the project objective of automated low-treewidth rewrites.

## Source Entries
### src_001: Answer Set Programming and Neurosymbolic AI: Applications and Future Perspectives (Invited Talk)
- URL: https://doi.org/10.1007/978-3-031-89366-7_1
- Year: 2025
- Summary: This source addresses answer set programming and neurosymbolic ai: applications and future perspectives (invited talk) for logic-based or neurosymbolic reasoning workloads.
- Contributions: []
- Claims: []
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []

### src_002: Solving Decision Theory Problems with Probabilistic Answer Set Programming
- URL: https://doi.org/10.1017/s1471068424000474
- Year: 2025
- Summary: Abstract Solving a decision theory problem usually involves finding the actions, among a set of possible ones, which optimize the expected reward, while possibly accounting for the uncertainty of the environment.
- Contributions: In this paper, we introduce the possibility to encode decision theory problems with Probabilistic Answer Set Programming under the credal semantics via decision atoms and utility attributes.; To solve the task, we propose an algorithm based on three layers of Algebraic Model Counting, that we test on several synthetic datasets against an algorithm that adopts answer set enumeration.
- Claims: To solve the task, we propose an algorithm based on three layers of Algebraic Model Counting, that we test on several synthetic datasets against an algorithm that adopts answer set enumeration.; Empirical results show that our algorithm can manage non-trivial instances of programs in a reasonable amount of time.
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []

### src_003: Reasoning with Restricted Statistical Statements in Probabilistic Answer Set Programming: Complexity and Algorithms
- URL: https://doi.org/10.24963/kr.2025/6
- Year: 2025
- Summary: Statistical statements are an expressive tool for representing statistical information of a domain of interest.
- Contributions: Recently, these statements were given a meaning in the context of Probabilistic Answer Set Programming (PASP), allowing one to encode properties like "x% of elements of a domain have the feature y".; Although the computational complexity of different tasks in PASP is well known, the complexity of restricted programs composed only of statistical statements and probabilistic facts has not been studied.; 2022) from non-tight programs. For simplicity, we present
- Claims: Although the computational complexity of different tasks in PASP is well known, the complexity of restricted programs composed only of statistical statements and probabilistic facts has not been studied.; As a first contribution, we address this problem, confirming that even in seemingly restricted cases the complexity is high.; one can efficiently answer queries along treewidth decompositions. We obtain precise upper bounds and we show that
- Key equations/definitions: Tree Decompositions. Given a graph G = (V, E), where V; decomposition (TD) of G is a pair T = (T, χ) where T is a; the following properties: i) V = t∈T χ(t); ii) for all pairs; in the body of rules of the form #count{V : T } = C where
- Assumptions: 2008), we assume that tree decompositions (T, χ) are nice,; ai ̸∈ J for a probabilistic fact pi :: ai . If ai is not a probabilistic fact, ϕ(ai , J) is assumed to return 1. Line 8 joins; From now on, given the efficient translation to locally provable programs, we assume P is locally provable (see Definition 3). We start with a simple dynamic programming
- Limitations: []
- Future work: with some directions for future works.; Conclusion and Future Work; parameterized complexity study for probabilistic logic programming. As future work, we plan to extend the investigation to different semantics and different metrics and develop

### src_004: Most Probable Explanation in Probabilistic Answer Set Programming
- URL: https://doi.org/10.24963/ijcai.2025/1006
- Year: 2025
- Summary: Most Probable Explanation (MPE) is a fundamental problem in statistical relational artificial intelligence.
- Contributions: In the context of Probabilistic Answer Set Programming (PASP), solving MPE is still an open research problem.; In this paper, we present three novel approaches for solving the MPE task in PASP that are based on: i) Algebraic Model Counting, ii) Answer Set Programming (ASP), and iii) ASP with quantifiers (ASP(Q)).
- Claims: In this paper, we present three novel approaches for solving the MPE task in PASP that are based on: i) Algebraic Model Counting, ii) Answer Set Programming (ASP), and iii) ASP with quantifiers (ASP(Q)).; These approaches are implemented and evaluated against existing solvers across different datasets and configurations.
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []

### src_005: dPASP: A Probabilistic Logic Programming Environment For Neurosymbolic Learning and Reasoning
- URL: https://doi.org/10.24963/kr.2024/69
- Year: 2024
- Summary: We present dPASP, a novel declarative probabilistic logic programming framework that allows for the specification of discrete probabilistic models by neural predicates, relational logic constraints, and interval-valued probabilistic choices.
- Contributions: This expressive combination facilitates the construction of models that combine low-level perception (images, texts, etc) and common-sense reasoning, thus providing an excellent tool for neurosymbolic reasoning.; To support all such features, we discuss several semantics for probabilistic logic programs that allow one to express nondeterminism, non-monotonic reasoning, contradiction, and (vague) probabilistic knowledge.
- Claims: To support all such features, we discuss several semantics for probabilistic logic programs that allow one to express nondeterminism, non-monotonic reasoning, contradiction, and (vague) probabilistic knowledge.; We also discuss how gradient-based learning can be performed with neural predicates and probabilistic choices under selected semantics.
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []

### src_006: Fast Inference for Probabilistic Answer Set Programs via the Residual Program
- URL: https://doi.org/10.48550/arxiv.2408.07524
- Year: 2024
- Summary: When we want to compute the probability of a query from a Probabilistic Answer Set Program, some parts of a program may not influence the probability of a query, but they impact on the size of the grounding.
- Contributions: Identifying and removing them is crucial to speed up the computation.; Algorithms for SLG resolution offer the possibility of returning the residual program which can be used for computing answer sets for normal programs that do have a total well-founded model.; probability. In this paper, we propose to exploit the residual program for performing inference.; In this paper we proposed to speed up inference in PASP via extraction of the residual
- Claims: Algorithms for SLG resolution offer the possibility of returning the residual program which can be used for computing answer sets for normal programs that do have a total well-founded model.; The residual program does not contain the parts of the program that do not influence the probability.; AS(P WF ) = AS(P ) by Lemma 1, so we prove that ASBPqr (P WF ) = AS(Pqr ). For the
- Key equations/definitions: rules of the form r = h : − b1 , . . . , bm , not c1 , . . . , not cm , where h, bi for i = 1, . . . , m and; cj for j = 1, . . . , n are atoms. Given a rule r, we call H(r) = h, B + (r) = {b1 , . . . , bm },; B − (r) = {c1 , . . . , cn }, B(r) = {b1 , . . . , bm , not c1 , . . . , not cm } the head, positive body,; is P I = {r ∈ ground(P ) | B + (r) ⊆ I, B − (r) ∩ I = ∅}. A stable model or answer set
- Assumptions: by not assuming a specific distribution but allowing all the possible ones, leading to the
- Limitations: []
- Future work: these alternative semantics: exploring this is an interesting future work. We consider the

### src_007: Solving Decision Theory Problems with Probabilistic Answer Set Programming
- URL: https://doi.org/10.48550/arxiv.2408.11371
- Year: 2024
- Summary: Solving a decision theory problem usually involves finding the actions, among a set of possible ones, which optimize the expected reward, possibly accounting for the uncertainty of the environment.
- Contributions: In this paper, we introduce the possibility to encode decision theory problems with Probabilistic Answer Set Programming under the credal semantics via decision atoms and utility attributes.; To solve the task we propose an algorithm based on three layers of Algebraic Model Counting, that we test on several synthetic datasets against an algorithm that adopts answer set enumeration.; attributes. To solve the task we propose an algorithm based on three layers of Algebraic Model; sets enumeration. This can be adopted only on small domains, so we consider it as a baseline. We propose a second algorithm, based on three layers of Algebraic Model Counting
- Claims: To solve the task we propose an algorithm based on three layers of Algebraic Model Counting, that we test on several synthetic datasets against an algorithm that adopts answer set enumeration.; Empirical results show that our algorithm can manage non trivial instances of programs in a reasonable amount of time.
- Key equations/definitions: literals F . An example of aggregate atom is #count{A : p(A)} = 2, that is true if the; are given by the set ASB (P) = {A ∩ B | A ∈ AS(P)}.; The program has 5 answer sets: AS(P) = {{}, {a, qr}, {b, qr}, {b, qr, a}, {b, nqr}}. If we; wi |∀m∈AS(wi ), m|=q
- Assumptions: path of the credal semantics and we refrain from assuming a certain distribution for; two the decision atoms yielding these values. Note that we assume that decision atoms; We assume that programs have already been translated into equivalent 3AMC instances, where the propositional theory is a propositional formula in conjunctive normal
- Limitations: []
- Future work: 9 Conclusions and Future Works; time. A possible future work consists of proposing a formalization of the decision theory

### src_008: Symbolic Parameter Learning in Probabilistic Answer Set Programming
- URL: https://doi.org/10.48550/arxiv.2408.08732
- Year: 2024
- Summary: Parameter learning is a crucial task in the field of Statistical Relational Artificial Intelligence: given a probabilistic logic program and a set of observations in the form of interpretations, the goal is to learn the probabilities of the facts in the program such that the probabilities of the interpretations are maximized.
- Contributions: In this paper, we propose two algorithms to solve such a task within the formalism of Probabilistic Answer Set Programming, both based on the extraction of symbolic equations representing the probabilities of the interpretations.; The first solves the task using an off-the-shelf constrained optimization solver while the second is based on an implementation of the Expectation Maximization algorithm.; interpretations are maximized. In this paper, we propose two algorithms to solve such a task; In this paper, we propose two algorithms to learn the parameters of probabilistic
- Claims: The first solves the task using an off-the-shelf constrained optimization solver while the second is based on an implementation of the Expectation Maximization algorithm.; Empirical results show that our proposals often outperform existing approaches based on projected answer set enumeration in terms of quality of the solution and in terms of execution time.
- Key equations/definitions: a world w whose probability is P (w) = a∈w p · a̸∈w (1 − p), where with a ∈ w we; P (q) = [P(q), P(q)] = [; wi ∈W |∀m∈AS(wi ), m|=q; wi ∈W |∃m∈AS(wi ), m|=q
- Assumptions: []
- Limitations: []
- Future work: future work.; but often requires an excessive amount of memory. As a future work we plan to consider

### src_009: Probabilistic Answer Set Programming with Discrete and Continuous Random Variables
- URL: https://doi.org/10.48550/arxiv.2409.20274
- Year: 2024
- Summary: Probabilistic Answer Set Programming under the credal semantics (PASP) extends Answer Set Programming with probabilistic facts that represent uncertain information.
- Contributions: The probabilistic facts are discrete with Bernoulli distributions.; However, several real-world scenarios require a combination of both discrete and continuous random variables.; In this paper we propose Hybrid Probabilistic Answer Set Programming, an extension
- Claims: However, several real-world scenarios require a combination of both discrete and continuous random variables.; In this paper, we extend the PASP framework to support continuous random variables and propose Hybrid Probabilistic Answer Set Programming (HPASP).; show how to generate the discretized program and then we prove the correctness of the; same. We show that the probability of obtaining a program w in the hybrid sampling
- Key equations/definitions: v(A) : − #count{X : b(X)} = A. Here, variable A is unified with the integer resulting; with |AS(P )| its cardinality. If AS(P ) = ∅ we say that P is unsatisfiable. If we consider; 2009)): ASB (P ) = {A ∩ B | A ∈ AS(P )}.; a world w is defined as P (w) = fi ∈w Πi · fi 6∈w (1 − Πi ).
- Assumptions: answer set program”, we assume that the program follows the credal semantics. Similarly to the DS, the CS defines a probability distribution over worlds. However, every; usual, we assume that all the probabilistic facts are independent and that they cannot; obtained by assuming X takes value x and y is the same. In other words, inside an
- Limitations: the answer sets very expensive and sampling it with only 8 GB of memory is not feasible.
- Future work: we plan to extend our framework to also consider comparisons involving more than one

### src_010: Reusing d-DNNFs for Efficient Feature-Model Counting
- URL: https://doi.org/10.1145/3680465
- Year: 2024
- Summary: Feature models are commonly used to specify valid configurations of a product line.
- Contributions: In industry, feature models are often complex due to numerous features and constraints.; Thus, a multitude of automated analyses have been proposed.
- Claims: Thus, a multitude of automated analyses have been proposed.; Many of those rely on computing the number of valid configurations, which typically depends on solving a # SAT problem, a computationally expensive operation.
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []

### src_011: Efficient Slicing of Feature Models via Projected d-DNNF Compilation
- URL: https://doi.org/10.1145/3691620.3695594
- Year: 2024
- Summary: Configurable systems often contain components from different fields or disciplines that are relevant for distinct stakeholders.
- Contributions: For instance, tests or analyses targeting interactions of the software of a cyber-physical system may be only applicable for software components.; However, managing such components in isolation is not trivial due, for instance, interdependencies between features.
- Claims: However, managing such components in isolation is not trivial due, for instance, interdependencies between features.; Feature models are a common formalism to specify such dependencies.
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []

### src_012: Learning the Parameters of Probabilistic Answer Set Programs
- URL: https://doi.org/10.1007/978-3-031-55630-2_1
- Year: 2024
- Summary: This source addresses learning the parameters of probabilistic answer set programs for logic-based or neurosymbolic reasoning workloads.
- Contributions: []
- Claims: []
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []

### src_013: Symbolic Parameter Learning in Probabilistic Answer Set Programming
- URL: https://doi.org/10.1017/s1471068424000334
- Year: 2024
- Summary: Abstract Parameter learning is a crucial task in the field of Statistical Relational Artificial Intelligence: given a probabilistic logic program and a set of observations in the form of interpretations, the goal is to learn the probabilities of the facts in the program such that the probabilities of the interpretations are maximized.
- Contributions: In this paper, we propose two algorithms to solve such a task within the formalism of Probabilistic Answer Set Programming, both based on the extraction of symbolic equations representing the probabilities of the interpretations.; The first solves the task using an off-the-shelf constrained optimization solver while the second is based on an implementation of the Expectation Maximization algorithm.; interpretations are maximized. In this paper, we propose two algorithms to solve such a task; In this paper, we propose two algorithms to learn the parameters of probabilistic
- Claims: The first solves the task using an off-the-shelf constrained optimization solver while the second is based on an implementation of the Expectation Maximization algorithm.; Empirical results show that our proposals often outperform existing approaches based on projected answer set enumeration in terms of quality of the solution and in terms of execution time.
- Key equations/definitions: w whose probability is P (w) = a∈w p · a∈w (1 − p), where with a ∈ w we indicate that; P (q) = [P (q), P (q)] = [; wi ∈W |∀m∈AS(wi ), m|=q; wi ∈W |∃m∈AS(wi ), m|=q
- Assumptions: []
- Limitations: []
- Future work: future work.; PASTA but often requires an excessive amount of memory. As a future work we plan

### src_014: Probabilistic Answer Set Programming with Discrete and Continuous Random Variables
- URL: https://doi.org/10.1017/s1471068424000437
- Year: 2024
- Summary: Abstract Probabilistic Answer Set Programming under the credal semantics extends Answer Set Programming with probabilistic facts that represent uncertain information.
- Contributions: The probabilistic facts are discrete with Bernoulli distributions.; However, several real-world scenarios require a combination of both discrete and continuous random variables.; In this paper, we propose H PASP, an extension of PASP under the CS that allows both
- Claims: However, several real-world scenarios require a combination of both discrete and continuous random variables.; In this paper, we extend the PASP framework to support continuous random variables and propose Hybrid Probabilistic Answer Set Programming.; show how to generate the discretized program, and then we prove the correctness of the; same. We show that the probability of obtaining a program w in the hybrid sampling
- Key equations/definitions: An example of a rule r0 containing an aggregate is v(A) :− #count{X : b(X)} = A. Here,; with |AS(P )| its cardinality. If AS(P ) = ∅ we say that P is unsatisﬁable. If we consider; 2009)): ASB (P ) = {A ∩ B | A ∈ AS(P )}.; a world w is deﬁned as P (w) = fi ∈w Πi · fi ∈w (1 − Πi ).
- Assumptions: In the following, when we write “probabilistic answer set program,” we assume that the; usual, we assume that all the probabilistic facts are independent and that they cannot; obtained by assuming X takes value x and y is the same. In other words, inside an
- Limitations: more than 30,000 rules, which make the generation of the answer sets very expensive and
- Future work: number of rules and probabilistic facts. In the future, we plan to extend our framework to

### src_015: Scalable Neural-Probabilistic Answer Set Programming
- URL: https://doi.org/10.1613/jair.1.15027
- Year: 2023
- Summary: The goal of combining the robustness of neural networks and the expressiveness of symbolic methods has rekindled the interest in Neuro-Symbolic AI.
- Contributions: Deep Probabilistic Programming Languages (DPPLs) have been developed for probabilistic logic programming to be carried out via the probability estimations of deep neural networks (DNNs).; However, recent SOTA DPPL approaches allow only for limited conditional probabilistic queries and do not offer the power of true joint probability estimation.; not offer the power of true joint probability estimation. In our work, we propose an easy; In the ablation study experiments, we present the average over five runs with different
- Claims: However, recent SOTA DPPL approaches allow only for limited conditional probabilistic queries and do not offer the power of true joint probability estimation.; In our work, we propose an easy integration of tractable probabilistic inference within a DPPL.; predicate. To scale well, we show how to prune the stochastically insignificant parts of the; Now, let us define the semantics of SLASH. To this end, we show how to integrate
- Key equations/definitions: a rule of the form c = v with c ∈ {h(x)} and v ∈ {v1 , . . . , vn }. Furthermore, we denote; with Πnpp a set of NPPs of the form stated in (Eq. (1)) and rnpp the set of all rules c = v; rname = {c = Goat, c = Rocks, . . . , c = Clouds} for the example depicted in Fig. 2. Rules; 1{h(x) = v1 ; . . . ; h(x) = vn }1.
- Assumptions: Next, let us assume that we have a query Q for which we want to compute the probability; keep in mind that NPPs introduce random choices. Since all the potential solutions; Proof. W.l.o.g, we assume the program Π(θ) to entail a single NPP, and it can be called; compute a query’s success probability. Since we assume the underlying solver to be given,
- Limitations: Hence, we make the following contributions in this work, addressing limitations in expressing the full range of probabilistic inference types and scalability of DPPLs. First, we; this limitation, we introduce Neural-Probabilisitic Predicates (NPPs).; One limitation is that matching objects to slots has n! possible assignments. To overcome
- Future work: from natural language to programmatic queries. We leave this for future work.; bottleneck again, and we leave it for future work. The results of these experiments can be; in future work. First, VQAR shows bigger parts of a program are optional to answer the

### src_016: Neural Probabilistic Logic Programming in Discrete-Continuous Domains
- URL: https://doi.org/10.48550/arxiv.2303.04660
- Year: 2023
- Summary: Neural-symbolic AI (NeSy) allows neural networks to exploit symbolic background knowledge in the form of logic.
- Contributions: It has been shown to aid learning in the limited data regime and to facilitate inference on out-of-distribution data.; Probabilistic NeSy focuses on integrating neural networks with both logic and probability theory, which additionally allows learning under uncertainty.
- Claims: Probabilistic NeSy focuses on integrating neural networks with both logic and probability theory, which additionally allows learning under uncertainty.; A major limitation of current probabilistic NeSy systems, such as DeepProbLog, is their restriction to finite probability distributions, i.e., discrete random variables.
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []

### src_017: Scalable Neural-Probabilistic Answer Set Programming
- URL: https://doi.org/10.48550/arxiv.2306.08397
- Year: 2023
- Summary: The goal of combining the robustness of neural networks and the expressiveness of symbolic methods has rekindled the interest in Neuro-Symbolic AI.
- Contributions: Deep Probabilistic Programming Languages (DPPLs) have been developed for probabilistic logic programming to be carried out via the probability estimations of deep neural networks.; However, recent SOTA DPPL approaches allow only for limited conditional probabilistic queries and do not offer the power of true joint probability estimation.; of true joint probability estimation. In our work, we propose an easy integration of tractable; Hence, we make the following contributions in this work. First, we propose a novel
- Claims: However, recent SOTA DPPL approaches allow only for limited conditional probabilistic queries and do not offer the power of true joint probability estimation.; In our work, we propose an easy integration of tractable probabilistic inference within a DPPL.; Now, let us define the semantics of SLASH. To this end, we show how to integrate; Previously, we showed that the main advantage of SLASH lies in the efficient integration
- Key equations/definitions: A NPP abbreviates a rule of the form c = v with c ∈ {h(x)} and v ∈ {v1 , . . . , vn }.; the set of all rules c = v of one NPP, which denotes the possible outcomes, obtained from; a NPP in Πnpp, e.g., rname = {c = Goat, c = Rocks, . . . , c = Clouds} for the example; 1{h(x) = v1 ; . . . ; h(x) = vn }1
- Assumptions: Next, let us assume that we have a query Q at hand for which we want to compute; Proof. W.l.o.g, we assume the program Π(θ) to entail a single NPP, and it can be called; utilize a single MLP trained via Hungarian loss, i.e., they assume shared parameters for
- Limitations: certain limitations concerning inference capabilities. To resolve this issue, we introduce; One limitation is that matching objects to slots has n! possible assignments. To overcome this problem, we adopt a similar strategy to external functions in CLINGO. We use; step towards unraveling the solving bottleneck to lift the symbolic overhead. Nonetheless,
- Future work: from natural language to programmatic queries. We leave this for future work.; many consequences, we found the following shortcomings to be resolved in future work.

### src_018: dPASP: A Comprehensive Differentiable Probabilistic Answer Set Programming Environment For Neurosymbolic Learning and Reasoning
- URL: https://doi.org/10.48550/arxiv.2308.02944
- Year: 2023
- Summary: We present dPASP, a novel declarative probabilistic logic programming framework for differentiable neuro-symbolic reasoning.
- Contributions: The framework allows for the specification of discrete probabilistic models with neural predicates, logic constraints and interval-valued probabilistic choices, thus supporting models that combine low-level perception (images, texts, etc), common-sense reasoning, and (vague) statistical knowledge.; To support all such features, we discuss the several semantics for probabilistic logic programs that can express nondeterministic, contradictory, incomplete and/or statistical knowledge.; We present dPASP, a novel declarative probabilistic logic programming framework for differentiable neuro-symbolic reasoning. The framework allows for the specification of discrete probabilistic models with neural predicates, logic constraints and interval-valued probabilistic choices,; In this section, we present two preliminary experiments
- Claims: To support all such features, we discuss the several semantics for probabilistic logic programs that can express nondeterministic, contradictory, incomplete and/or statistical knowledge.; We also discuss how gradient-based learning can be performed with neural predicates and probabilistic choices under selected semantics.
- Key equations/definitions: I(head(r)) ≥ I(body(r)). I is a model of a program if; it satisfies all of its rules. We define a partial order ≤ (reflexive, antisymmetric and transitive) of interpretations as:; I0 ≤ I1 if and only if I0 (A) ≤ I1 (A) for all A. A model I; is minimal if there is no model I ′ ≤ I such that I ̸= I ′ . If
- Assumptions: We review some background knowledge on logic and probabilistic logic programming. We assume the reader has some; neural facts, rules and annotated disjunctions), as we assume
- Limitations: []
- Future work: []

### src_019: NeurASP: Embracing Neural Networks into Answer Set Programming
- URL: https://doi.org/10.48550/arxiv.2307.07700
- Year: 2023
- Summary: We present NeurASP, a simple extension of answer set programs by embracing neural networks.
- Contributions: By treating the neural network output as the probability distribution over atomic facts in answer set programs, NeurASP provides a simple and effective way to integrate sub-symbolic and symbolic computation.; We demonstrate how NeurASP can make use of a pre-trained neural network in symbolic computation and how it can improve the neural network's perception result by applying symbolic reasoning in answer set programming.; We present NeurASP, a simple extension of answer set programs by embracing neural networks.; In this paper, we present a simple extension of answer set
- Claims: We demonstrate how NeurASP can make use of a pre-trained neural network in symbolic computation and how it can improve the neural network's perception result by applying symbolic reasoning in answer set programming.; Also, NeurASP can be used to train a neural network better by training with ASP rules so that a neural network not only learns from implicit correlations from the data but also from the explicit complex semantic constraints expressed by the rules.; computation. We demonstrate how NeurASP can; We demonstrate how NeurASP can be useful for some
- Key equations/definitions: neural atoms. Let σ nn be the set of all atoms mi (t) = vj that; the form c = v, where c ∈ {m1 (t), . . . , me (t)} and v ∈; which introduces propositional atoms digit1 (d) = 0,; digit1 (d) = 1, . . . , digit1 (d) = 9.
- Assumptions: We assume that neural network M allows an arbitrary tensor; We assume that the camera is at the same height as the objects.; models associated with Π. Assume a NeurASP program
- Limitations: []
- Future work: models. The future work includes how to make learning

### src_020: NeurASP
- URL: https://doi.org/10.1007/978-3-031-39179-8_7
- Year: 2023
- Summary: This source addresses neurasp for logic-based or neurosymbolic reasoning workloads.
- Contributions: []
- Claims: []
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []

### src_021: “What if?” in Probabilistic Logic Programming
- URL: https://doi.org/10.1017/s1471068423000133
- Year: 2023
- Summary: Abstract A ProbLog program is a logic program with facts that only hold with a specified probability.
- Contributions: In this contribution, we extend this ProbLog language by the ability to answer “What if” queries.; Intuitively, a ProbLog program defines a distribution by solving a system of equations in terms of mutually independent predefined Boolean random variables.
- Claims: Intuitively, a ProbLog program defines a distribution by solving a system of equations in terms of mutually independent predefined Boolean random variables.; In the theory of causality, Judea Pearl proposes a counterfactual reasoning for such systems of equations.
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []

### src_022: Inference in Probabilistic Answer Set Programming Under the Credal Semantics
- URL: https://doi.org/10.1007/978-3-031-47546-7_25
- Year: 2023
- Summary: Abstract Probabilistic Answer Set Programming under the credal semantics (PASP) describes an uncertain domain through an answer set program extended with probabilistic facts.
- Contributions: The PASTA language leverages PASP to express statistical statements.; A solver with the same name allows to perform inference in PASTA programs and, in general, in PASP.; while fup for the upper probability. We propose as outer semiring Rout =; In this paper, we proposed aspcs, an algorithm based on aspmc to perform
- Claims: A solver with the same name allows to perform inference in PASTA programs and, in general, in PASP.; In this paper, we investigate inference in PASP, propose a new inference algorithm called aspcs based on Second Level Algebraic Model Counting (2AMC), and implement it into the aspmc solver.; next section we show how we adapted this formulation to perform inference in
- Key equations/definitions: P (q) = [P (q), P (q)] where:; wi |∀m∈AS(wi ), m|=q; wi |∃m∈AS(wi ), m|=q; cs ( C ): - # count { X : buy ( spaghetti , X )} = C0 ,
- Assumptions: []
- Limitations: once. We call this algorithm aspcs. A limitation is that aspmc currently does
- Future work: []

### src_023: "What if?" in Probabilistic Logic Programming
- URL: https://doi.org/10.48550/arxiv.2305.15318
- Year: 2023
- Summary: A ProbLog program is a logic program with facts that only hold with a specified probability.
- Contributions: In this contribution we extend this ProbLog language by the ability to answer "What if" queries.; Intuitively, a ProbLog program defines a distribution by solving a system of equations in terms of mutually independent predefined Boolean random variables.
- Claims: Intuitively, a ProbLog program defines a distribution by solving a system of equations in terms of mutually independent predefined Boolean random variables.; In the theory of causality, Judea Pearl proposes a counterfactual reasoning for such systems of equations.
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []

### src_024: Ranked Enumeration for MSO on Trees via Knowledge Compilation
- URL: https://doi.org/10.4230/lipics.icdt.2024.25
- Year: 2023
- Summary: We study the problem of enumerating the satisfying assignments for circuit classes from knowledge compilation, where assignments are ranked in a specific order.
- Contributions: In particular, we show how this problem can be used to efficiently perform ranked enumeration of the answers to MSO queries over trees, with the order being given by a ranking function satisfying a subset-monotonicity property.; Assuming that the number of variables is constant, we show that we can enumerate the satisfying assignments in ranked order for so-called multivalued circuits that are smooth, decomposable, and in negation normal form (smooth multivalued DNNF).; we move on in this section to our main technical contribution. Specifically, we present an; use Brodal queues to quickly “jump” over ⊎-gates. Second, in Section 4.2, we present a
- Claims: Assuming that the number of variables is constant, we show that we can enumerate the satisfying assignments in ranked order for so-called multivalued circuits that are smooth, decomposable, and in negation normal form (smooth multivalued DNNF).; There is no preprocessing and the enumeration delay is linear in the size of the circuit times the number of values, plus a logarithmic term in the number of assignments produced so far.; knowledge compilation, where assignments are ranked in a specific order. In particular, we show; Assuming that the number of variables is constant, we show that we can enumerate the satisfying
- Key equations/definitions: τ (x) = σ(x) for every x ∈ Y ∩ Z. In this case, we denote by τ ▷◁ σ the assignment of DY ∪Z; defined following the natural join, i.e., for y ∈ Y \ Z we set (τ ▷◁ σ)(y) := τ (y), for z ∈ Z \ Y; we set (τ ▷◁ σ)(z) := σ(z), and for x ∈ Z ∩ Y , we set (τ ▷◁ σ)(x) to the common value; τ (x) = σ(x). Two assignments τ ∈ DY and σ ∈ DZ are disjoint if Y ∩ Z = ∅: then they are
- Assumptions: Assuming that the number of variables is constant, we show that we can enumerate the satisfying; the number of assignments produced so far. If we further assume that the circuit is deterministic; variables are assumed to be first-order, considering the answers of Q on a tree T given as input
- Limitations: []
- Future work: We leave several questions open for future work. For instance, our efficient algorithms

### src_025: An Abstract CNF-to-d-DNNF Compiler Based on Chronological CDCL
- URL: https://doi.org/10.1007/978-3-031-43369-6_11
- Year: 2023
- Summary: Abstract We present Abstract CNF2dDNNF , a calculus describing an approach for compiling a formula in conjunctive normal form (CNF) into deterministic negation normal form (d-DNNF).
- Contributions: It combines component-based reasoning with a model enumeration approach based on conflict-driven clause learning (CDCL) with chronological backtracking.; Its properties, such as soundness and termination, carry over to implementations which can be modeled by it.; Abstract. We present Abstract CNF2dDNNF, a calculus describing; Our Contributions. We present Abstract CNF2dDNNF, ACD for short,
- Claims: Its properties, such as soundness and termination, carry over to implementations which can be modeled by it.; We provide a correctness proof and a detailed example.; Fig. 1. For the sake of readability, we show only the formula on which a rule is; after the execution of any rule. Then we prove that for any closed component it
- Key equations/definitions: computation signiﬁcantly. Consider F = (a ∨ b) ∧ (c ∨ d) deﬁned over the set of; variables V = {a, b, c, d}. Its search space consists of 24 = 16 variable assignments. The formula F can be partitioned into F1 = (a∨b) and F2 = (c∨d) deﬁned; over the sets of variables V1 = {a, b} and V2 = {c, d}, respectively, and such that; F = F1 ∧ F2 . Due to V1 ∩ V2 = ∅, d-DNNF representations of F1 and F2 can
- Assumptions: Now assume unit propagation has been carried out until completion, no conﬂict has occurred and there are still unassigned variables (line 8). If F |I can be; in N as follows. Suppose a component C is assigned level “d” and assume its formula is decomposed into two subformulae. The corresponding subcomponents; assume that prior to the application of a rule the invariants in Deﬁnition 1
- Limitations: consistency, validity, clausal entailment, and implicants, can not be executed eﬃciently on them [9]. Tackling these and other computationally expensive problems is the aim of the knowledge compilation paradigm [13]. The idea is to; 7. Bollig, B., Buttkus, M.: On limitations of structured (deterministic) DNNFs. Theory Comput. Syst. 64(5), 799–825 (2020)
- Future work: Future Research Directions. We plan to implement a proof of concept of

### src_026: Top-Down Knowledge Compilation for Counting Modulo Theories
- URL: https://doi.org/10.48550/arxiv.2306.04541
- Year: 2023
- Summary: Propositional model counting (#SAT) can be solved efficiently when the input formula is in deterministic decomposable negation normal form (d-DNNF).
- Contributions: Translating an arbitrary formula into a representation that allows inference tasks, such as counting, to be performed efficiently, is called knowledge compilation.; Top-down knowledge compilation is a state-of-the-art technique for solving #SAT problems that leverages the traces of exhaustive DPLL search to obtain d-DNNF representations.; In line with top-down compilation for the propositional setting, we propose to compile modulo
- Claims: Top-down knowledge compilation is a state-of-the-art technique for solving #SAT problems that leverages the traces of exhaustive DPLL search to obtain d-DNNF representations.; While knowledge compilation is well studied for propositional approaches, knowledge compilation for the (quantifier free) counting modulo theory setting (#SMT) has been studied to a much lesser degree.
- Key equations/definitions: the background theory T are satisfied. For instance, in the example above, (x ≤ 1) entails; assigns (x ≥ 1) to true, the theory solver would additionally propagate (x ≤ 0) to be false. We; F = (x ≤ 0) ∨ (x ≥ 1), both literals could be assigned to true, forming a T -unsatisfiable; Figure 1: Different representations of (B1 ∨B2 )∧(¬B1 ∨A), with abbreviations B1 = (x < y−1),
- Assumptions: []
- Limitations: []
- Future work: Conclusion & Future Work; from SAT to #SAT. In future work, we aim to develop a tool based on these ideas, and plan to

### src_027: MAP Inference in Probabilistic Answer Set Programs
- URL: https://doi.org/10.1007/978-3-031-27181-6_29
- Year: 2023
- Summary: Abstract Reasoning with uncertain data is a central task in artificial intelligence.
- Contributions: In some cases, the goal is to find the most likely assignment to a subset of random variables, named query variables, while some other variables are observed.; This task is called Maximum a Posteriori (MAP).; In this paper, we propose an algorithm to perform both cautious MAP/MPE; We propose another possible encoding for the brave MPE task. For each
- Claims: This task is called Maximum a Posteriori (MAP).; When the set of query variables is the complement of the observed variables, the task goes under the name of Most Probable Explanation (MPE).
- Key equations/definitions: example of aggregate atom is 0 <= #sum{A : p(A)} <= 2.; ASB (P) = {A ∩ B | A ∈ AS(P)}.; wi |∃m∈AS(wi ), m|=q; wi ||AS(wi )|>0 ∧ m∈AS(wi ), m|=q
- Assumptions: We assume that the reader is familiar with the basic concepts of Logic Programming [18]. Here we consider the Answer Set Programming (ASP) syntax [9]; The Distribution Semantics assumes that all the probabilistic facts are independent and that every world is a logic program with a two-valued well-founded
- Limitations: []
- Future work: the paper with some ﬁnal remarks and possible future works.; In the future, we plan to test other ASP solvers such as WASP [1,2], adopt

### src_028: Approximate Inference in Probabilistic Answer Set Programming for Statistical Probabilities
- URL: https://doi.org/10.1007/978-3-031-27181-6_3
- Year: 2023
- Summary: Abstract “Type 1” statements were introduced by Halpern in 1990 with the goal to represent statistical information about a domain of interest.
- Contributions: These are of the form “x% of the elements share the same property”.; The recently proposed language PASTA (Probabilistic Answer set programming for STAtistical probabilities) extends Probabilistic Logic Programs under the Distribution Semantics and allows the definition of this type of statements.; than a few random variables are involved. Here, we propose several algorithms to perform both conditional and unconditional approximate inference in PASTA programs and test them on diﬀerent benchmarks. The; In this paper, we propose four algorithms to perform approximate inference in
- Claims: The recently proposed language PASTA (Probabilistic Answer set programming for STAtistical probabilities) extends Probabilistic Logic Programs under the Distribution Semantics and allows the definition of this type of statements.; To perform exact inference, PASTA programs are converted into probabilistic answer set programs under the Credal Semantics.
- Key equations/definitions: guards, ω1 and ω2 are arithmetic comparison operators (such as >, ≥, <, and; wi |∃m∈AS(wi ), m|=q; wi ||AS(wi )|>0 ∧ ∀m∈AS(wi ), m|=q; : - # count { X : rusty ( X ) , iron ( X ) } = RI ,
- Assumptions: We assume that the reader is familiar with the basic concepts of Logic Programming. For a complete treatment of the ﬁeld, see [18].; Note again that, during sampling, we assume that every world has at least one
- Limitations: []
- Future work: future work, we plan to better investigate the convergence of the algorithms and

### src_029: Probabilistic Answer Set Programming
- URL: https://doi.org/10.1201/9781003427421-6
- Year: 2023
- Summary: This source addresses probabilistic answer set programming for logic-based or neurosymbolic reasoning workloads.
- Contributions: []
- Claims: []
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []

### src_030: A Constrained Optimization Approach to Set the Parameters of Probabilistic Answer Set Programs
- URL: https://doi.org/10.1007/978-3-031-49299-0_1
- Year: 2023
- Summary: This source addresses a constrained optimization approach to set the parameters of probabilistic answer set programs for logic-based or neurosymbolic reasoning workloads.
- Contributions: []
- Claims: []
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []

### src_031: Lifted inference for statistical statements in probabilistic answer set programming
- URL: https://doi.org/10.1016/j.ijar.2023.109040
- Year: 2023
- Summary: In 1990, Halpern proposed the distinction between Type 1 and Type 2 statements: the former express statistical information about a domain of interest while the latter define a degree of belief.
- Contributions: An example of Type 1 statement is “30% of the elements of a domain share the same property” while an example of Type 2 statement is “the element x has the property y with probability p”.; Recently, Type 1 statements were given an interpretation in terms of probabilistic answer set programs under the credal semantics in the PASTA framework.
- Claims: Recently, Type 1 statements were given an interpretation in terms of probabilistic answer set programs under the credal semantics in the PASTA framework.; The algorithm proposed for inference requires the enumeration of all the answer sets of a given program, and so it is impractical for domains of not trivial size.
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []

### src_032: Anytime Weighted Model Counting with Approximation Guarantees for Probabilistic Inference
- URL: https://doi.org/10.4230/lipics.cp.2023.15
- Year: 2023
- Summary: Weighted model counting, that is, counting the weighted number of satisfying assignments of a propositional formula, is an important tool in probabilistic reasoning.
- Contributions: Recently, the use of projected weighted model counting (PWMC) has been proposed as an approach to formulate and answer probabilistic queries.; In this work, we propose a new simplified modeling language based on PWMC in which probabilistic inference tasks are modeled using a conjunction of Horn clauses and a particular weighting scheme for the variables.; probabilistic queries. In this work, we propose a new simplified modeling language based on PWMC; Subsequently, we propose a new, relatively simple solver that is specifically optimized to solve the
- Claims: In this work, we propose a new simplified modeling language based on PWMC in which probabilistic inference tasks are modeled using a conjunction of Horn clauses and a particular weighting scheme for the variables.; We show that the major problems of inference for Bayesian Networks, network reachability and probabilistic logic programming can be modeled in this language.; weighting scheme for the variables. We show that the major problems of inference for Bayesian; PWMC in more detail. We show that the aforementioned probabilistic inference tasks
- Key equations/definitions: F = (a ∨ b) ∧ (b ∨ c ∨ d), then a model counter will sum over the 11 models of F . On the; projected models (as setting b = ⊤ always makes F true).; that greatly reduce the number of constrained clauses in the input formula (like b = ⊤ in the; priority variables and D = V \ P the non-priority variables. In traditional projected weighted
- Assumptions: and unprojected problems are the same. In the rest of this work, we thus assume that the; solvers cannot assume that w(p) + w(¬p) = 1.; Secondly, we add the notion of distributions over the probabilistic variables. We assume
- Limitations: []
- Future work: optimizations can also be developed for our solver in future work.

### src_033: Neural-Probabilistic Answer Set Programming
- URL: https://doi.org/10.24963/kr.2022/48
- Year: 2022
- Summary: The goal of combining the robustness of neural networks and the expressivity of symbolic methods has rekindled the interest in Neuro-Symbolic AI.
- Contributions: One specifically interesting branch of research is deep probabilistic programming languages (DPPLs) which carry out probabilistic logical programming via the probability estimations of deep neural networks.; However, recent SOTA DPPL approaches allow only for limited conditional probabilistic queries and do not offer the power of true joint probability estimation.; First, we propose a novel form of predicates for DPPLs,; we propose an easy integration of tractable probabilistic inference within a DPPL. To this end we introduce SLASH,
- Claims: However, recent SOTA DPPL approaches allow only for limited conditional probabilistic queries and do not offer the power of true joint probability estimation.; In our work, we propose an easy integration of tractable probabilistic inference within a DPPL.; Our results indicate the advantage of true probabilistic density estimation via appropriate NPPs. Finally, we show that; DPPL has tackled. With our results, we show that SLASH
- Key equations/definitions: {assign_one_slot_to_one_object(X, O): slot(X)}=1 :- obj(O).; A NPP abbreviates a rule of the form c = v with c ∈; rnpp the set of all rules c = v of one NPP, which denotes; rcolor attr = {c = Red, c = Blue, c = Green, ...} for the
- Assumptions: assume data to be i.i.d., ground truth xi to be the all-ones; their predicted probability value P (XQ ,C) (xQi ), assuming; on the NPP and task. Furthermore, we assume that for the
- Limitations: this approach has certain limitations concerning inference
- Future work: Conclusion and Future Work; Interesting avenues for future work include benchmarking SLASH on additional data types and tasks. One should

### src_034: DeepStochLog: Neural Stochastic Logic Programming
- URL: https://doi.org/10.1609/aaai.v36i9.21248
- Year: 2022
- Summary: Recent advances in neural-symbolic learning, such as DeepProbLog, extend probabilistic logic programs with neural predicates.
- Contributions: Like graphical models, these probabilistic logic programs define a probability distribution over possible worlds, for which inference is computationally hard.; We propose DeepStochLog, an alternative neural-symbolic framework based on stochastic definite clause grammars, a kind of stochastic logic program.; for which inference is computationally hard. We propose DeepStochLog, an alternative neural-symbolic framework based
- Claims: We propose DeepStochLog, an alternative neural-symbolic framework based on stochastic definite clause grammars, a kind of stochastic logic program.; More specifically, we introduce neural grammar rules into stochastic definite clause grammars to create a framework that can be trained end-to-end.; a framework that can be trained end-to-end. We show that; Example 4 (Empty productions). We show a variant of the
- Key equations/definitions: atoms as well. Substitutions {V1 = t1 , ..., Vn = tk } are sets; and an atom u if and only if sθ = uθ. For more information,; d(G) = T and also say that derives(Gθ, T ) is true, with; P (derives(Gθ, T )) = di (Gθ)=T P (di (Gθ)), i.e. the sum
- Assumptions: assume that when such a query is called there is at most one answer
- Limitations: normalization constant, but this is computationally expensive.; There are several limitations of DeepStochLog that we
- Future work: []

### src_035: Efficient Knowledge Compilation Beyond Weighted Model Counting
- URL: https://doi.org/10.1017/s147106842200014x
- Year: 2022
- Summary: Abstract Quantitative extensions of logic programming often require the solution of so called second level inference tasks, that is, problems that involve a third operation, such as maximization or normalization, on top of addition and multiplication, and thus go beyond the well-known weighted or algebraic model counting setting of probabilistic logic programming under the distribution semantics.
- Contributions: We introduce Second Level Algebraic Model Counting (2AMC) as a generic framework for these kinds of problems.; As 2AMC is to (algebraic) model counting what forall-exists-SAT is to propositional satisfiability, it is notoriously hard to solve.; • We implement our contributions in the algebraic answer set counter aspmc (Eiter; • We evaluate our contributions on a range of benchmarks, demonstrating that drastically smaller circuits can be possible, and that our general tools are competitive
- Claims: As 2AMC is to (algebraic) model counting what forall-exists-SAT is to propositional satisfiability, it is notoriously hard to solve.; First level techniques based on Knowledge Compilation (KC) have been adapted for specific 2AMC instances by imposing variable order constraints on the resulting circuit.; the circuit size and thus decrease the eﬃciency of such approaches. We show that we can exploit; Before we further illustrate this formalism with tasks from the literature, we prove that
- Key equations/definitions: conditioning T on y. We use |= for the usual entailment relation of propositional logic.; A monoid M = (M, ⊗, e⊗ ) consists of an associative binary operation ⊗ with neutral element e⊗ that operates on elements of M . A commutative semiring S = (S, ⊕, ⊗, e⊕ , e⊗ ); distributes over ⊕ and e⊕ annihilates S, that is ∀s ∈ S : s⊗e⊕ = e⊕ = e⊕ ⊗s.; • P = ([0, 1], +, ·, 0, 1), the probability semiring,
- Assumptions: Let A = (T , XI , XO , αI , αO , SI , SO , t) be a 2AMC instance, where T is an XO -ﬁrst sdDNNF. Then, we can compute 2AMC(A) in polynomial time in the size of T assuming; in polynomial time, assuming constant time semiring operations, under the following
- Limitations: []
- Future work: []

### src_036: Weighted Model Counting with Twin-Width
- URL: https://doi.org/10.4230/lipics.sat.2022.15
- Year: 2022
- Summary: Bonnet et al.
- Contributions: (FOCS 2020) introduced the graph invariant twin-width and showed that many NP-hard problems are tractable for graphs of bounded twin-width, generalizing similar results for other width measures, including treewidth and clique-width.; In this paper, we investigate the use of twin-width for solving the propositional satisfiability problem (SAT) and propositional model counting.
- Claims: In this paper, we investigate the use of twin-width for solving the propositional satisfiability problem (SAT) and propositional model counting.; We particularly focus on Bounded-ones Weighted Model Counting (BWMC), which takes as input a CNF formula $F$ along with a bound $k$ and asks for the weighted sum of all models with at most $k$ positive literals.
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []

### src_037: Weighted Model Counting in FO2 with Cardinality Constraints and Counting Quantifiers: A Closed Form Formula
- URL: https://doi.org/10.1609/aaai.v36i5.20525
- Year: 2022
- Summary: Weighted First-Order Model Counting (WFOMC) computes the weighted sum of the models of a first-order logic theory on a given finite domain.
- Contributions: First-Order Logic theories that admit polynomial-time WFOMC w.r.t domain cardinality are called domain liftable.; We introduce the concept of lifted interpretations as a tool for formulating closed forms for WFOMC.; WFOMC, we propose an approach that provides a closedform for WFOMC with cardinality constraints and counting quantifiers from which the PTIME data complexity is
- Claims: We introduce the concept of lifted interpretations as a tool for formulating closed forms for WFOMC.; Using lifted interpretations, we reconstruct the closed-form formula for polynomial-time FOMC in the universally quantified fragment of FO2, earlier proposed by Beame et al.; quantifiers (a.k.a. C2 ) without losing domain-liftability. Finally, we show that the obtained closed-form motivates a natural definition of a family of weight functions strictly larger; a class of distributions called count distributions. We show
- Key equations/definitions: of elements for which a certain predicate holds. Counting quantifiers admit expressions of the form ∃≥m xΦ(x); ∀x1 . . . ∀xm .Φ(x1 , . . . , xm ), where X = {x1 , . . . , xm } is a; for Φ(x1 , . . . , xm ), where x = (x1 , . . . , xm ). Notice that; of domain constants. For every σ = (σ1 , . . . , σm ), m-tuple
- Assumptions: Due to Lemma 1, we can assume that in any grounding; 2u possible partial lifted interpretations τx which could assign truth values to these atoms. We assume that each such; R(x, x) are the atoms assigned by τx . Assuming the order
- Limitations: []
- Future work: []

### src_038: Approximate Inference for Neural Probabilistic Logic Programming
- URL: https://doi.org/10.24963/kr.2021/45
- Year: 2021
- Summary: DeepProbLog is a neural-symbolic framework that integrates probabilistic logic programming and neural networks.
- Contributions: It is realized by providing an interface between the probabilistic logic and the neural networks.; Inference in probabilistic neural symbolic methods is hard, since it combines logical theorem proving with probabilistic inference and neural network evaluation.
- Claims: Inference in probabilistic neural symbolic methods is hard, since it combines logical theorem proving with probabilistic inference and neural network evaluation.; In this work, we make the inference more efficient by extending an approximate inference algorithm from the field of statistical-relational AI.
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []

### src_039: NeurASP codebase
- URL: https://github.com/azreasoners/NeurASP
- Year: 2026
- Summary: NeurASP implementation and training scripts for ASP-neural integration.
- Contributions: NeurASP implementation and training scripts for ASP-neural integration.
- Claims: []
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []

### src_040: DeepProbLog codebase
- URL: https://github.com/ML-KULeuven/deepproblog
- Year: 2026
- Summary: Reference implementation for neural probabilistic logic programming baselines.
- Contributions: Reference implementation for neural probabilistic logic programming baselines.
- Claims: []
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []

### src_041: clingo solver
- URL: https://github.com/potassco/clingo
- Year: 2026
- Summary: Core ASP solver needed for stable-model enumeration baselines.
- Contributions: Core ASP solver needed for stable-model enumeration baselines.
- Claims: []
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []

### src_042: ASPMC codebase
- URL: https://github.com/raki123/aspmc
- Year: 2026
- Summary: Algebraic model counting and compilation backend for exact inference experiments.
- Contributions: Algebraic model counting and compilation backend for exact inference experiments.
- Claims: []
- Key equations/definitions: []
- Assumptions: []
- Limitations: []
- Future work: []
