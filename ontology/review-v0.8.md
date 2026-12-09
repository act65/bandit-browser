# Ontology review after batch 4 (ontology v0.8)

Input: the 12939 `unmapped` items in 2051 extractions, grouped into themes by one LLM pass with the ontology in context (`pipeline/review_unmapped.py`, opus). **Status: proposed, not applied.** 12939 of 12939 items were assigned to a theme.

| decision | themes | items | papers |
|---|---|---|---|
| ontology change | 10 | 4067 | 561 |
| result field | 3 | 748 | 113 |
| already expressible | 20 | 5590 | 913 |
| out of scope | 7 | 2534 | 371 |

## Ontology change

### Pure-exploration answer types and correctness criteria (830 items, 158 papers)

Add a node parameter `pure_exploration` (id_optional; applies to non-regret objectives) with field answer {best_arm, top_m, epsilon_good_set, threshold_classes, clustering_partition, ranking, best_feasible_arm, maximin_or_game_tree, functional_estimate, change_point, any_above_threshold}, field correctness {exact, epsilon_additive, epsilon_multiplicative, unverifiable_anytime, fdr_or_fwer_controlled}, and field transductive {yes, no}. Re-extract pure-exploration papers.

Examples: `Each sample is a categorical observation over n options; goal is to identify the mode (most probable option) of the sing` (abraham2013adaptive); `learner knows the number of options n` (abraham2013adaptive); `Arms (crowds) yield categorical samples over n options; all crowds share the same unique mode x*, which must be output a` (abraham2013adaptive); `objective trades off expected total cost sum_t c_{i_t} against the error rate, compared with omniscient benchmarks (best` (abraham2013adaptive)

### Market mechanisms: auctions, posted prices, dynamic pricing, bilateral/multilateral trade, market making (1080 items, 94 papers)

Extend market.mechanism with market_making, brokerage, multilateral_trade and joint_pricing_assortment, and add a market.feedback_side field {own_value_censored, competing_bid_revealed, one_bit, two_bit, full}. Budget-balance conditions (per-round, global) go in constraints.kind. Re-extract papers with market != not_applicable.

Examples: `Repeated second-price auction: bid B_t in [0,1]; utility (V_t - M_t)1{B_t >= M_t}; i.i.d. values V_t in [0,1] with mean ` (achddou2020efficient); `The value V_t is observed only when the auction is won (action-dependent censoring)` (achddou2020efficient); `Repeated second-price auction with i.i.d. values in [0,1] and i.i.d. opponent maximal bids with cdf F` (achddou2020efficient); `The value V_t is observed only when the auction is won (action-dependent censoring)` (achddou2020efficient)

### Dueling, preference and ranking feedback details (404 items, 67 papers)

Add preference.feedback {winner, top_m_ranking, full_ranking, pairwise_bit, choice_and_response_time} and preference.model values general_link and relaxed_sst (gamma-transitivity). Contextual linear-utility dueling uses a linear action space plus preference.model=utility_link. Re-extract dueling papers.

Examples: `Existence of a Condorcet winner a* with p_{a*,j} > 1/2 for all j; Delta_j := p_{a*,j} - 1/2; regret per step (Delta_{i_t` (agarwal2022asymptotically); `Stochastic triangle inequality (STI): eps_{i,k} <= eps_{i,j} + eps_{j,k} for b_i >= b_j >= b_k` (agarwal2022batched); `Stochastic triangle inequality (STI) holds` (agarwal2022batched); `Arbitrary (possibly infinite) arm set X with structure exploited by a black-box MAB algorithm (SBM)` (ailon2014reducing)

### Non-stationarity measures (path length, significant shifts, per-step drift, GP drift, random switches) (394 items, 62 papers)

Add a node parameter `nonstationarity` (id_optional, applies to switching/drifting/oblivious environments) with field measure {switches, variation_budget, path_length, significant_shifts, per_step_drift, stochastic_process, periodic}, field scope {global, per_arm_async, optimal_arm_only}, and field knowledge {known, unknown}. Order: switches ⊑ significant_shifts. Re-extract nonstationary papers.

Examples: `Reward distributions D_n(a) may change arbitrarily at every round (chosen by an oblivious adversary in advance); the com` (abbasiyadkori2022look); `The learner does not know S` (abbasiyadkori2022look); `learner knows the total number of per-arm changepoints C_T` (besson2019efficient); `Reward function evolves by Markov model f_{t+1} = sqrt(1-eps) f_t + sqrt(eps) g_{t+1}, g_t i.i.d. GP(0,k); eps is the va` (bogunovic2016time)

### Offline data, warm starts and transfer (possibly biased) (263 items, 41 papers)

Add extras value offline_data and a node parameter `offline_data` (id_optional) with field relation {same_distribution, shifted_known_bias_bound, shifted_unknown_bias, covariate_shift, confounded}, field collection {fixed_design, known_logging_policy, unknown_adaptive_policy}, and the size as variable n_offline. Purely offline policy learning with no interaction stays out of scope. Re-extract papers mentioning offline/warm-start data.

Examples: `An offline dataset of N_off pairwise preferences is given before the online phase. The compared action pairs are drawn i` (agnihotri2024online); `The learner knows the rater-competence parameters beta_BT and lambda_k.` (agnihotri2024online); `The prior over theta is Gaussian N(mu_0, Sigma_0).` (agnihotri2024online); `offline preference dataset of size N from a rater with competence (lambda, beta) used to warm-start` (agnihotri2025best)

### Strategic agents, incentivized exploration, persuasion and contract design (350 items, 40 papers)

Add a node parameter `strategic` (id_optional) with field kind {not_applicable, strategic_arms, myopic_agents_bic, principal_agent_contract, bayesian_persuasion, strategic_buyer, incentive_payments} and field observes {agent_action, agent_type, outcome_only}. It refines extras.strategic_arms. Stackelberg regret goes in comparator. Re-extract papers with extras.strategic_arms.

Examples: `Principal-agent contract design: principal posts payment vector f in [0,1]^m over m outcomes; a fresh agent type drawn i` (ai2026minimax); `Feedback is the realized outcome category (one-hot vector), which reveals the realized profit and is richer than scalar ` (ai2026minimax); `Learner knows the number of outcomes m and the public value vector v, but not action sets, costs, type distribution or o` (ai2026minimax); `arms are strategic agents with private values-per-click v_i <= v_max reported as bids; reward of arm i is v_i times a Be` (babaioff2008characterizing)

### Delay and feedback-timing details (289 items, 38 papers)

Mostly covered by the delay node. Add delay.observability values capacity_limited (a tracked-feedback cap C, with C_cap as a variable) and evolving_partial, and a delay.knowledge value clairvoyant (delay known at play). Delay-as-payoff goes in delay.coupling=reward_dependent. Re-extract delay papers.

Examples: `The cost of pulling an arm equals its feedback delay: the delay X_k(t) is observed at slot t+X_k(t); delays are integer-` (avrachenkov2012interest); `costs are minimized (losses)` (avrachenkov2012interest); `The cost of pulling an arm equals its feedback delay; delays integer-valued with support in [1, D]` (avrachenkov2012interest); `costs are minimized (losses)` (avrachenkov2012interest)

### Causal bandits (interventions, graph knowledge, observed variables) (220 items, 28 papers)

Add a node parameter `causal` (id_optional; applies when extras contains causal) with fields graph {known, essential_graph_known, unknown}, interventions {atomic, subset, soft, conditional}, observation {reward_only, all_nodes, parents_of_reward}, confounders {none, hidden}, and mechanism {general, linear_sem, glm}. Order: known ⊑ unknown and atomic ⊑ subset. Re-extract causal papers.

Examples: `Arms are hard interventions do(W=w) on subsets of n discrete variables with domain size K_dom; (K_dom+1)^n arms` (elahi2024partial); `Unknown semi-Markovian causal graph with latent confounders; all observed variables are observed after each intervention` (elahi2024partial); `Interventional faithfulness and gap assumptions (epsilon for ancestrality, gamma for latent confounders, eta lower bound` (elahi2024partial); `The learner knows the gap constants epsilon, gamma, eta, the max degree bound d_max, the number of nodes n and domain si` (elahi2024partial)

### Multinomial-logit choice and assortment feedback (136 items, 19 papers)

Mostly expressible as feedback=choice with combinatorial.reward=mnl_revenue. Add market.mechanism joint_pricing_assortment for assortment-plus-price actions, and record kappa and the known revenues in learner_knows. Small change: re-extract only pricing-assortment papers.

Examples: `Multinomial logit (MNL) choice model: offering assortment S, the customer purchases product i in S with probability v_i/` (agrawal2017bandit); `Expected revenue R(S,v) = sum_{i in S} r_i v_i/(1+sum_{j in S} v_j) is nonlinear in the parameters` (agrawal2017bandit); `No-purchase most likely: v_i <= v_0 = 1 for all products (Assumption 4.1)` (agrawal2017bandit); `Feasible assortments given by totally unimodular constraints A x(S) <= b and downward closed` (agrawal2017bandit)

### Switching and movement costs (101 items, 15 papers)

Add a node parameter `switching` (id_optional; applies when extras contains switching_cost) with field cost {unit, known_constant, per_base_arm, metric_movement, time_varying_revealed} and field form {additive_penalty, hard_budget}. Order: unit ⊑ known_constant. Re-extract switching-cost papers.

Examples: `regret includes a switching cost lambda per switch (lambda_sw); the learner knows lambda_sw` (amir2022better); `regret includes a switching cost lambda per switch (lambda_sw); the learner knows lambda_sw` (amir2022better); `stochastically constrained: E[l_{t,i} - l_{t,i*}] = Delta_i constant over time (C = 0 case)` (amir2022better); `unit switching cost (lambda = 1) added to the regret` (amir2022better)

## Result field

### Continuous optimisation / BCO query details and computational oracles (372 items, 49 papers)

Query points outside K, averaging over two queries, biased gradient oracles, domain sandwiching rB⊆K⊆RB, regression/ERM/projection oracles and comparator-adaptive bounds in R^d are result conditions or algorithm requirements. Only feedback (two_point/first_order) and domain stay in the setting.

Examples: `Hessian of each loss has rank at most one` (abernethy2017online); `losses are non-negative and bounded by B (loss-only setting)` (abernethy2017online); `the learner knows the loss bound B (Gaussian variant sets delta = 1/(BT))` (abernethy2017online); `loss-only: losses <l_t, x> are non-negative on X` (abernethy2017online)

### Context and action-set distribution regularity (diversity, eigenvalue, margin, smoothed, i.i.d. feature sets) (245 items, 36 papers)

Covariate diversity, minimum-eigenvalue, compatibility, margin and anti-concentration conditions, along with smoothed-adversary perturbation levels, are result conditions. Only context=stochastic/adversarial (and environment adversarial_smoothed) belongs in the setting.

Examples: `The set of K feature vectors (one per arm) is drawn i.i.d. each round from a distribution p_A` (ariu2020thresholded); `Sparsity index s_0 unknown to the learner; ||theta||_1 <= s_1, theta_min >= s_2/s_0, ||A||_inf <= s_A` (ariu2020thresholded); `Compatibility condition on the expected Gram matrix (constant phi_0)` (ariu2020thresholded); `Relaxed symmetry of the context distribution (constant nu)` (ariu2020thresholded)

### Regret notions and comparator variants (131 items, 28 papers)

Lenient, satisficing, Nash-welfare, interval/adaptive, smoothed, KL-regularised, policy and stopping-time regret, and regret against a reference arm, are result quantity/comparator choices. Consider adding the comparator values satisficing_threshold, kl_regularized_optimum and reference_arm.

Examples: `policy regret against constant action sequences (counterfactual losses under adversary's reaction)` (arora2012online); `learner knows the adversary's memory bound m` (arora2012online); `action set is the full power set of the ground set; regret is exact (not alpha) policy regret for submodular minimizatio` (arora2012online); `policy regret measured against piecewise-constant sequences with at most s switches` (arora2012online)

## Already expressible

### Combinatorial structure: nonlinear rewards, smoothness, approximation oracles, full-bandit feedback, click models (796 items, 126 papers)

Guidance: use combinatorial.{family, reward, outcome_dependence, loss_scale}. Full-bandit aggregate feedback is feedback=bandit, click models are feedback=cascade or triggered_semi_bandit, and TPM/bounded-smoothness constants and approximation oracles go in conditions with quantity alpha_regret.

Examples: `Each arm a has a known threshold tau_a (expected cost per observation); the reward of a pulled arm is the sum over clien` (achab2018profitable); `Each pulled arm yields a random number C_a(t) in [c_a^-, c_a^+] of i.i.d. observations per round, independent of rewards` (achab2018profitable); `Any subset of arms (including the empty set) may be pulled each round` (achab2018profitable); `Joint reward f:[0,1]^K->[0,1] of individual arm rewards is permutation invariant (Assumption 1), monotone: good arms gen` (agarwal2020dart)

### Constraints: knapsack/BwK, safety, conservative baselines, fairness, long-term and ROI constraints (870 items, 105 papers)

Guidance: map every constraint to extras (knapsack_constraints/safety_constraints/fairness) plus constraints.{kind, violation, known_baseline, signal}. Signed costs, Slater margins and known thresholds go in conditions/learner_knows. Constrained best-arm identification uses the pure-exploration node.

Examples: `Each pull yields a d-dimensional observation vector in [0,1]^d; objective is a known concave L-Lipschitz function f of t` (agrawal2014bandits); `Constraint: average observed vector should lie in a known convex set S; regret in constraints is distance to S` (agrawal2014bandits); `Learner knows f and S` (agrawal2014bandits); `Benchmark is the optimal dynamic policy, bounded via the best distribution p* over arms` (agrawal2014bandits)

### Structured actions and parameters (low-rank matrix/tensor, sparsity, latent clusters, special action geometries) (534 items, 92 papers)

Guidance: use action_set.{shape, parameter_structure (sparse/low_rank/clustered), parameter_sharing}. Matrix/tensor arms are linear with the ambient dimension d, ranks and sparsity are variables, and cluster/user structure uses parameter_structure=clustered.

Examples: `sparsity level ||theta*||_0 not known to the learner` (abbasiyadkori2012online); `actions are the n! vertices (permutations) of the n-permutahedron in R^n, d = n` (ailon2013bandit); `actions are vertices of the permutahedron rescaled into [-1,1]^n (Q_n = 2/(n-1) P_n), d = n` (ailon2013bandit); `arms lie in a closed subset of the unit ball of a separable (possibly infinite-dimensional) Hilbert space` (akhavan2025bernstein)

### Non-standard feedback structures (censored/one-bit, partial monitoring games, extra/paid observations, side signals, advice access) (667 items, 88 papers)

Guidance: censored/one-bit/threshold observations are feedback=partial_monitoring. Extra or paid observations are free_or_paid_observations, decoupled exploration is decoupled, advice from M experts is limited_advice, and loss predictions or surrogate signals are extras.loss_predictions / auxiliary_signals. Known loss and feedback matrices go in learner_knows.

Examples: `Censored feedback: per venue i the learner observes r_i = min(v_i, s_i), allowing a subgradient of the concave reward` (agarwal2010optimal); `Allocations v_i >= 0 with sum_i v_i <= V^t, volumes V^t in {1..V}; learner knows the volume bound V` (agarwal2010optimal); `Reward is sum_i min(v_i, s_i) (concave in allocations); comparator is best fixed unit-to-venue assignment opt in {1..K}^` (agarwal2010optimal); `Integer allocations u_i >= 0 with sum_i u_i <= V^t, V^t <= V; integer liquidities s_i; censored feedback min(u_i, s_i) p` (agarwal2010optimal)

### Model selection, corralling, meta-learning and multi-task structure (338 items, 52 papers)

Guidance: corralling and nested classes use reward_model.selection. Sequential or parallel tasks with shared priors or representations use extras.multi_task, with the task count and representation rank as variables.

Examples: `Model selection over M black-box base bandit algorithms; regret compared to the best base algorithm` (abbasiyadkori2020regret); `The learner knows a high-probability (possibly data-dependent) upper bound U on the regret of the optimal base algorithm` (abbasiyadkori2020regret); `mu_{*,t} must be constant over time (i.i.d. contexts)` (abbasiyadkori2020regret); `Model selection over log(T) epsilon-greedy base algorithms with exploration rates 2^i/t` (abbasiyadkori2020regret)

### Noise and variance model details (160 items, 50 papers)

Guidance: use noise plus noise_detail.variance (heteroscedastic_revealed, action_dependent for parameter noise). Known per-arm variances go in learner_knows, and finite-support/multinomial or one-parameter families map to exponential_family/general_model_class, with ranges in conditions.

Examples: `mean rewards bounded |<x,theta*>| <= G (G may exceed 1)` (abbasiyadkori2012online); `mean rewards bounded |<x,theta*>| <= G` (abbasiyadkori2012online); `losses bounded |<l_t,x>| <= M (M not necessarily 1)` (agarwal2017price); `gaps Delta_i(t) <= 1 assumed` (agrawal2013lints)

### Corruption and contamination details (214 items, 41 papers)

Guidance: map to environment=stochastic_corrupted plus corruption.{adversary (strong_after_action), budget_measure, model (huber_probability for eps-contamination), target}. Whether C is known goes in learner_knows, and Byzantine-agent fractions are multi-agent.

Examples: `corruption probability epsilon in (0,1/2) is known to the learner` (agrawal2023crimed); `corruption distributions are arbitrary (possibly unbounded) and may vary over time` (agrawal2023crimed); `corruption probability epsilon in (0,1/2) is known to the learner` (agrawal2023crimed); `corruption distributions are arbitrary (possibly unbounded) and may vary over time` (agrawal2023crimed)

### Risk-aware / distributional objectives (CVaR, quantile, mean-variance, max, Sharpe, general functionals) (261 items, 40 papers)

Guidance: any arm-ranking by a functional of the reward distribution (CVaR, VaR/quantile, median, mean-variance, Sharpe, max/support end, Lipschitz functional of the CDF, win probability) sets target_functional.kind; the level (alpha, rho, lambda) goes in conditions and whether it is known goes in learner_knows.

Examples: `Best arm is defined as the arm with lowest CVaR at a fixed level alpha (risk-aware objective), not highest mean` (a2019concentration); `Arm distributions are light-tailed (sub-exponential) and continuous with strictly increasing CDF (C1)` (a2019concentration); `The learner knows the CVaR level alpha` (a2019concentration); `Target is CVaR at level alpha, not the mean` (a2019concentration)

### Feedback-graph details (observability, knowledge, domination, probabilistic edges) (191 items, 40 papers)

Guidance: weakly observable graphs, known or revealed-before-action graphs, noisy or weighted side observations and random edges map to the feedback_graph fields. Domination or clique numbers are variables, and knowledge of them goes in learner_knows.

Examples: `for the tuned bound, the learner knows upper bounds m_t on mas(G_t) (their sum) to set eta` (alon2013from); `for the tuned bound, the learner knows upper bounds alpha_t on alpha(G_t) (their sum) to set eta` (alon2013from); `graphs drawn i.i.d. each round from Erdos-Renyi model with arc density r; for the tuned bound the learner knows r` (alon2013from); `the time-t graph G_t is disclosed at the beginning of round t, before prediction (not the whole sequence in advance)` (alon2013from)

### Kernel / GP / NTK specifics (205 items, 39 papers)

Guidance: kernel_rkhs plus kernel.family (NTK or arcsin is family=other). A GP sample path adds bayesian_prior, domain shapes (sphere, manifold) go in conditions, and the NTK eigenvalue lambda_0 is a variable.

Examples: `NTK complexity S_{T,n}(h) unknown to the learner` (awasthi2021neural); `Each round n arm-reward pairs (x_{t,i}, r_{t,i}) are drawn i.i.d. from a fixed unknown distribution D; arms are feature ` (ban2021exploitation); `Reward r = h(x) + noise with h an arbitrary unknown function; regret compares to max_i h(x_{t,i}) each round` (ban2021exploitation); `rho-separability of contexts and of normalized network gradients` (ban2021exploitation)

### Bayesian priors, prior misspecification and information-theoretic settings (181 items, 37 papers)

Guidance: instance_assumptions.bayesian_prior with quantity bayesian_regret, plus learner_knows.prior when the algorithm uses it. Prior misspecification and the prior family go in conditions, and an arbitrary prior over adversarial loss sequences keeps the adversarial environment.

Examples: `Objective is the prior-averaged probability of misidentification E_H[P(J != i*(mu) | mu)]` (atsidakou2022bayesian); `Independent Gaussian prior mu_i ~ N(nu_i, sigma_0^2) with common prior variance sigma_0^2` (atsidakou2022bayesian); `Arm-dependent known reward variances sigma_i^2` (atsidakou2022bayesian); `Objective is the prior-averaged probability of misidentification` (atsidakou2022bayesian)

### Privacy and replicability details (211 items, 35 papers)

Guidance: extras.differential_privacy plus privacy.{model (local/central/shuffle/joint/replicable), protected, type}. The privacy level delta is a learner_knows entry, and LDP-via-randomised-response is a condition.

Examples: `epsilon-differential privacy w.r.t. change of an entire loss vector (sequence of predictions must be private)` (agarwal2017price); `epsilon-differential privacy w.r.t. change of an entire loss vector` (agarwal2017price); `epsilon-differential privacy w.r.t. change of an entire loss vector` (agarwal2017price); `epsilon-differential privacy w.r.t. change of an entire loss vector` (agarwal2017price)

### Smoothness/regularity of mean function (Hölder in context, local smoothness, metric/covering structure, unimodality) (248 items, 34 papers)

Guidance: Lipschitz/Hölder/local smoothness w.r.t. a partition use function_class (lipschitz, holder_smooth, local_smoothness_at_optimum, unimodal). Smoothness in contexts uses reward_model.kind=nonparametric_smooth_in_context, and near-optimality/zooming dimensions are variables.

Examples: `Mean reward functions f_a(x) are L-Lipschitz in the context x in R^d` (arya2025batcheda); `Margin condition with exponent alpha_margin in (0,1]: P(0 < f*(X)-f_a(X) <= delta) <= D_alpha delta^alpha_margin` (arya2025batcheda); `Context density bounded below by c > 0 on a bounded domain` (arya2025batcheda); `The batch grid t_m = floor(a t_{m-1}^gamma) uses gamma=(1+alpha_margin)/(2+d), so the learner knows the margin exponent ` (arya2025batcheda)

### Batched, limited-adaptivity, memory and streaming constraints (122 items, 29 papers)

Guidance: use extras.batched with batched.grid (static/adaptive), rare_policy_updates, or streaming_bounded_memory. The number of passes and memory bits are variables, and context-blind vs context-aware batching goes in conditions.

Examples: `Batch sizes may be chosen adaptively; the learner uses at most B (= M_batch) adaptive rounds and knows B` (agarwal2022batched); `Batch sizes may be chosen adaptively; at most a given number of batches` (agarwal2022batched); `Algorithm is allowed B_pass passes over the (possibly adversarially ordered, order may change across passes) stream of a` (agarwal2022sharp); `Arm can be played only while in memory; discarded arms are forgotten until re-encountered in a later pass` (agarwal2022sharp)

### Heavy-tail moment details (raw vs central, unknown order/bound, arm-specific orders) (83 items, 26 papers)

Guidance: heavy-tailed rewards are noise=heavy_tailed with noise_detail.moment = raw/central; whether eps_m and the moment bound are known goes in learner_knows (omit them for parameter-free results); per-arm orders or truncated-nonnegativity of the optimal arm go in conditions.

Examples: `Raw p-th moment bound E|X|^p < u with p in (1,2] (eps_m = p-1); estimator uses p, u and delta for truncation` (a2019concentration); `paper's epsilon is eps_m and paper's B is u_mom (bound on E|X|^(1+epsilon)), both known to the learner` (agrawal2019optimal); `arm distributions belong to a KL right dense class (e.g. all light-tailed distributions with unbounded support, or distr` (agrawal2019optimal); `moment order epsilon may be any positive number (not restricted to (0,1]); the moment bound B is on the uncentred moment` (agrawal2021regret)

### Sampling costs, budgets, multi-fidelity and cost-aware stopping (152 items, 21 papers)

Guidance: per-arm sampling costs, total-cost budgets and fidelities use query_cost.{kind, budget_type}. Cost-plus-error objectives with learner-chosen stopping are quantity other with the cost c in conditions.

Examples: `continuous time: signals dx_a = mu_a pi_a dt + sigma_a sqrt(pi_a) dW_a` (adusumilli2022sample); `flow sampling cost c per unit time; learner chooses an adaptive stopping time tau and pays c*tau` (adusumilli2022sample); `objective is minimax (max over means) expected regret = simple-regret-type loss of the implemented arm plus sampling cos` (adusumilli2022sample); `arm variances sigma_1^2, sigma_0^2 are known; learner knows the cost c` (adusumilli2022sample)

### Sleeping arms, availability, blocking and action-set generation (103 items, 18 papers)

Guidance: extras.sleeping_arms / time_varying_action_sets with action_set.time_varying (i.i.d. action sets are oblivious_sequence plus a condition). Blocking, cool-down and pull limits use extras.arm_pull_limits.

Examples: `after each pull, an arm is blocked for a random number of rounds (stochastic delay with unknown arm-dependent distributi` (atsidakou2021combinatorial); `feasible family is an independence system (hereditary property)` (atsidakou2021combinatorial); `access to an (alpha,beta)-approximation oracle: returns alpha-approximate max-weight feasible subset w.p. beta` (atsidakou2021combinatorial); `comparator is the optimal online policy that knows reward/delay distributions but not delay realizations (Condition 1)` (atsidakou2021combinatorial)

### Model misspecification (117 items, 16 papers)

Guidance: reward_model.kind=misspecified with the misspecification level as a variable (eps_mis). Whether it is known goes in learner_knows, and gap-adjusted or average-squared variants go in conditions.

Examples: `true function f* is only epsilon-uniformly approximated (sup norm) by an RKHS function of norm <= B` (bogunovic2021misspecified); `the learner knows the misspecification level epsilon` (bogunovic2021misspecified); `true function f* is only epsilon-uniformly approximated (sup norm) by an RKHS function of norm <= B; epsilon unknown to ` (bogunovic2021misspecified); `action sets D_t subset of D drawn i.i.d. each round` (bogunovic2021misspecified)

### Arm reservoirs, many/infinitely many arms, short-lived arms (99 items, 16 papers)

Guidance: extras.infinitely_many_arms. The reservoir regularity exponent beta and the proportion of optimal arms are variables (in learner_knows if known), and arm lifetimes or arrivals use time_varying_action_sets.

Examples: `n items and m users; in each round a user drawn uniformly at random from m users arrives (observed)` (ariu2020regret); `no-repetition constraint: an item cannot be recommended twice to the same user` (ariu2020regret); `items are randomly assigned to one of K unknown clusters (prob alpha_k) when first recommended; success rate depends on ` (ariu2020regret); `regime m >= n, T = o(mn), log(m) = o(n)` (ariu2020regret)

### Learner knowledge of link functions, norm bounds and constants (38 items, 15 papers)

Guidance: learner_knows is open over the variable registry, so a known link (with k_mu, c_mu), a known norm bound S, a known noise level or kappa are learner_knows entries, and the specific link (logistic) goes in conditions.

Examples: `link function is the logistic function mu(z)=1/(1+exp(-z)), known to the learner` (abeille2020instance); `link function is the logistic function, known to the learner` (abeille2020instance); `link function is the logistic function, known to the learner` (abeille2020instance); `logistic link mu(z)=1/(1+e^{-z}); kappa = 1/c_mu with 1/kappa <= mu_dot(x^T theta) for all x, theta in Theta; L_mu = 1/4` (bae2026logistic)

## Out of scope

### State-dependent reward dynamics: Markov/restless arms, rotting/rising, recovery, queues, age-of-information, control (605 items, 91 papers)

Out of scope under the existing scope rule (environment markovian; extras restless/rotting_or_rising/mortal_arms): rewards that depend on a state driven by the learner's history are close to RL. The extractor should tag them so resolve.py drops them.

Examples: `n i.i.d. two-state Markov channels with transition probabilities p_ij known to the learner (myopic policy needs only the` (ahmad2008optimality); `objective is maximizing discounted total reward over finite horizon T with discount beta in [0,1]` (ahmad2008optimality); `initial belief vector omega(1) known` (ahmad2008optimality); `n i.i.d. two-state Markov channels with known transition probabilities` (ahmad2008optimality)

### Application-specific models, non-bandit learning problems and extraction notes (567 items, 86 papers)

Out of scope: classification with bandit feedback, conformal prediction, LLM decoding/routing, Pandora's box, queue-based deferral, performative prediction, inference/CLT properties and symbol-mapping notes. These are application details or non-interactive learning guarantees, not bandit setting features. Pull out the underlying bandit structure only when it is standard.

Examples: `Recommender shows a menu of k out of n items (K=n, m=k); the agent picks one item with probability proportional to prefe` (agarwal2022diversified); `Recommender observes the chosen item and its adversarial linear reward` (agarwal2022diversified); `Diversity constraint: empirical item distribution must have entropy at least c (H_c)` (agarwal2022diversified); `Benchmark is the best item distribution in H_c intersected with EIRD(M), the everywhere-instantaneously-realizable set` (agarwal2022diversified)

### Multi-agent, federated, decentralized, collision and two-sided matching settings (649 items, 81 papers)

Out of scope under the existing scope rule (extras multi_player_collision / multi_agent_cooperative / federated): multi-agent and distributed learning is kept out of the atlas.

Examples: `N agents on an undirected connected network communicate only with neighbours via a doubly stochastic matrix W; each comm` (afsharrad2025multi); `each agent observes local reward with its own parameter theta^i; regret measured w.r.t. the global (average) parameter` (afsharrad2025multi); `the learner knows the network's second largest eigenvalue magnitude |lambda_2| and the weight matrix W` (afsharrad2025multi); `stage-wise conservative constraint: expected reward at every round >= (1-alpha) times known baseline reward r_{b,t}; lea` (afsharrad2025multi)

### RL / MDP / games and equilibrium objectives (340 items, 46 papers)

Out of scope per extractor_out_of_scope: MDPs, episodic RL, Markov games and equilibrium/duality-gap objectives are not single-learner bandit problems.

Examples: `arms are entries of an m x n payoff matrix; learner picks mixed strategies (x_t, y_t) for both players and observes nois` (abe2026thompson); `performance measured by cumulative duality gap sum_t Gap(x_t,y_t)` (abe2026thompson); `payoff matrix assumed to have a unique Nash equilibrium` (abe2026thompson); `arms are entries of a payoff matrix; learner controls both players' mixed strategies` (abe2026thompson)

### Multi-objective / vector rewards / Pareto regret (222 items, 35 papers)

Out of scope per the v0.5 user decision: multi-objective (vector-valued) rewards, Pareto sets and hypervolume objectives are excluded.

Examples: `D users each with own preference matrix; each duel yields a vector of D independent binary preference outcomes` (ahmed2026multi); `each user has a unique Condorcet winner (Assumption 3.1); score s_d(i)=2 P_{d,i,a*_d}` (ahmed2026multi); `objective is Nash Social Welfare (product of users' expected scores) over mixed policies; regret is against the NSW-opti` (ahmed2026multi); `the learner knows the number of users D and uses the number of distinct Condorcet winners |A*| to tune the exploration l` (ahmed2026multi)

### Quantum oracle access (96 items, 19 papers)

Out of scope per the v0.5 user decision: quantum oracle / superposition-query access is excluded.

Examples: `Arms are two-qubit quantum states measured with a fixed known Witness Basis Measurement; the target quantity S_E(rho_i) ` (bharati2024batch); `Promise that exactly one arm lies below the threshold zeta = 0; the learner knows the threshold` (bharati2024batch); `The confidence width uses the sub-Gaussian scale sigma of the samples` (bharati2024batch); `Arms are two-qubit quantum states measured with a Witness Basis Measurement; target is a quadratic functional S_E(rho_i)` (bharati2024batch)

### Adversarial attacks on learners (attacker's objective) (55 items, 14 papers)

Out of scope per extractor_out_of_scope: these give guarantees for an attacker (target-arm pulls, attack cost), not for the learner.

Examples: `K may be infinite under reward attacks` (ding2021robust); `corrupted rewards must stay in [0,1]; true rewards Y_t in [0,1]` (ding2021robust); `attacker is omniscient and sees the current action before corrupting` (ding2021robust); `attack cost is sum_a ||tilde x_{t,a} - x_{t,a}||; attacked features must have norm <= 1` (ding2021robust)
