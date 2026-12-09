# Candidate gaps

Settings whose best upper and lower bounds differ (polynomial gaps first). Rates are growth exponents per variable; K, d, 1/Δ in the regime T large. *Candidates only*: check for resolving papers outside the corpus before calling a gap open.

## stochastic · K-armed · rewards in [0,1] · K=2 (`S-a242a6a8`, 8 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- best upper: `log(T)/Delta_min` (O; lee2025revisiting Corollary 5.4); `8*log(T*theta)/Delta_min` (exact; mansour2015bayesian Lemma 10.5); `Min(Delta_min*T, Delta_min*n_star + 8*log(T*theta)/Delta_min)` (exact; mansour2015bayesian Lemma 10.5)
- best lower: `1/eps_gap` (liminf; inherited from kobzar2022based Theorem 6); `1/eps_gap` (liminf; inherited from kobzar2022based Theorem 11)
- relies on inherited bounds: True

## stochastic · K-armed · heavy_tailed · knows eps_m, u_mom (`S-627cbfec`, 7 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 2·log^-1 vs lower 1 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- best upper: `sum_subopt(Delta_i + (u**(eps_m + 1)/Delta_i)**(1/eps_m)*(C_1*log(T*(Delta_i/u)**((eps_m + 1)/eps_m)/(C_1*K)) + C_2*K))` (exact; wei2020minimax Theorem 8)
- best lower: `(K - 1)*log(Delta**2*T/(K - 1))/(4*Delta)` (exact; inherited from lattimore2015ocucb Theorem 19); `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## stochastic · K-armed · general_model_class · knows reward_family (`S-d1559e2c`, 7 papers): regret, instance_dependent — **poly gap**
- T: upper 1 vs lower 0·log^1 (poly_gap)
- best upper: `Min(T*mu_star, D_star*mu_star + T*eps_star + sqrt(D_star*T*mu_star))` (O; inherited from carpentier2026revealing Theorem 2)
- best lower: `sum_subopt(Delta_i/KL_i)*log(T)` (liminf; lai1985asymptotically Theorem 1)
- relies on inherited bounds: True

## stochastic · K-armed · general_model_class (`S-59004b20`, 6 papers): regret, instance_dependent — **poly gap**
- T: upper 1 vs lower 0·log^1 (poly_gap)
- best upper: `Min(T*mu_star, D_star*mu_star + T*eps_star + sqrt(D_star*T*mu_star))` (O; carpentier2026revealing Theorem 2)
- best lower: `sum_subopt(Delta_i/KL_i)*log(T)` (liminf; inherited from lai1985asymptotically Theorem 1)
- relies on inherited bounds: True

## stochastic · K-armed · heavy_tailed (`S-810267a7`, 4 papers): regret, worst_case — **poly gap**
- K: upper 0.333333 vs lower 0.5 (poly_gap)
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `K**(2*eps_m/(3*eps_m + 3))*T**((eps_m + 3)/(3*eps_m + 3))*u_mom**(1/(eps_m + 1))` (O_tilde; genalti2026parameter Theorem (thr:adaptive_unknown_parameters))
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · heavy_tailed (`S-810267a7`, 4 papers): regret, instance_dependent — **poly gap**
- Delta: upper -1 vs lower 1 (poly_gap)
- K: upper 0.333333 vs lower 1 (poly_gap)
- T: upper 0.666667 vs lower 0·log^1 (poly_gap)
- best upper: `T**(2/3)*sum_subopt(Delta_i)/K**(2/3)` (limsup; genalti2026parameter Theorem (thr:adaptive_unknown_parameters))
- best lower: `(K - 1)*log(Delta**2*T/(K - 1))/(4*Delta)` (exact; inherited from lattimore2015ocucb Theorem 19); `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · partial_monitoring feedback · rewards in [0,1] (`S-b0f3ec08`, 4 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · partial_monitoring feedback · rewards in [0,1] (`S-b0f3ec08`, 4 papers): hp_regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 4*sqrt(log(3/delta)) + 1) + T**(1/3)*(2*sqrt(log(M_size)*log(3/delta)) + sqrt(log(M_size)) + 4*log(3/delta)) + 2*sqrt(log(M_size))*log(3/delta)` (exact; inherited from skalse2026online Theorem 3)
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## stochastic · K-armed · graph_feedback feedback · rewards in [0,1] (`S-17629d79`, 3 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 0 (poly_gap)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- best upper: `(1 + pi**2/3)*sum_arms(Delta_i) + 8*sum_subopt(log(T)/Delta_i)` (exact; inherited from auer2002ucb1 Theorem 1); `sum_subopt(c_alpha/Delta_i + (alpha_ucb2 + 1)*(4*alpha_ucb2 + 1)*log(2*Delta_i**2*E*T)/(2*Delta_i))` (exact; inherited from auer2002ucb1 Theorem 2); `Delta_max*K*(1 + pi**2/3) + sum_subopt(6*log(T)/Delta_i)` (exact; inherited from chen2014combinatorial Equation (eq:mabnew), Section 3.2)
- best lower: `log(T)` (Omega; caron2012leveraging Theorem 1)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · rewards in [0,1] · finite (`S-ae1ef192`, 3 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- d: upper 1 vs lower 1 (tight)
- best upper: `Delta_max*m_arms*(1 + pi**2/3) + sum_arms(12*L_size**2*a_max**2*log(T)/Delta_i_min)` (exact; chen2013combinatorial Section 4.3); `Delta_max*(pi**2*L*d/3 + d + 4*L**2*a_max**2*d*(L + 1)*log(T)/Delta_min**2)` (exact; gai2010combinatorial Theorem (c1:upperbound))
- best lower: `m*(d - m)*log(T)/(4*Delta)` (liminf; inherited from kveton2014tight Proposition 1); `(d - m)*log(T)/(4*Delta)` (liminf; inherited from kveton2014matroid Theorem 4)
- relies on inherited bounds: True

## bai_fixed_confidence · stochastic · K-armed · exponential_family · unique_optimal_arm · knows reward_family (`S-9bc788a0`, 3 papers): sample_complexity, instance_dependent — **poly gap**
- Delta: upper 2 vs lower 0 (poly_gap)
- K: upper 1 vs lower 0 (poly_gap)
- best upper: `T_star*alpha_exp*log(1/delta)` (limsup; garivier2016optimal Proposition 5.1); `T_star*alpha_exp*log(1/delta)` (limsup; garivier2016optimal Theorem 5.2)
- best lower: `log(1/delta)` (Omega; inherited from yang2024best Theorem 5)
- relies on inherited bounds: True

## stochastic · K-armed · bernoulli · K=2 (`S-f67b3e86`, 3 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- best upper: `46*sum_subopt(Max(1, log(Delta_i**2*T/2))/Delta_i)` (exact; inherited from audibert2009moss Theorem 6); `(1 + pi**2/3)*sum_arms(Delta_i) + 8*sum_subopt(log(T)/Delta_i)` (exact; inherited from auer2002ucb1 Theorem 1); `sum_subopt(c_alpha/Delta_i + (alpha_ucb2 + 1)*(4*alpha_ucb2 + 1)*log(2*Delta_i**2*E*T)/(2*Delta_i))` (exact; inherited from auer2002ucb1 Theorem 2)
- best lower: `1/eps_gap` (liminf; inherited from kobzar2022based Theorem 6); `1/eps_gap` (liminf; inherited from kobzar2022based Theorem 11)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows function_class (`S-60f6f53d`, 3 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows function_class (`S-60f6f53d`, 3 papers): regret, instance_dependent — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `C_R*d_star*sqrt(T*log(Max(E, T/delta)))*(M_b + d_star*sqrt(B_mis*log(Max(E, 11*log(T/delta))))) + 2*M_b + 8*c_u*d_star*sqrt(B_mis*T)*log(11*M_b*log(T)/delta)` (exact; inherited from pacchiano2020regret Theorem A.6) [delta=1/T]
- best lower: `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · partial_monitoring feedback · rewards in [0,1] (`S-bc858c15`, 3 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · partial_monitoring feedback · rewards in [0,1] (`S-bc858c15`, 3 papers): hp_regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 4*sqrt(log(3/delta)) + 1) + T**(1/3)*(2*sqrt(log(M_size)*log(3/delta)) + sqrt(log(M_size)) + 4*log(3/delta)) + 2*sqrt(log(M_size))*log(3/delta)` (exact; inherited from skalse2026online Theorem 3)
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## stochastic · K-armed · heavy_tailed · knows eps_m (`S-847cdb6f`, 3 papers): regret, worst_case — **poly gap**
- K: upper 0.333333 vs lower 0.5 (poly_gap)
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `K**(2*eps_m/(3*eps_m + 3))*T**((eps_m + 3)/(3*eps_m + 3))*u_mom**(1/(eps_m + 1))` (O_tilde; inherited from genalti2026parameter Theorem (thr:adaptive_unknown_parameters))
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · heavy_tailed · knows eps_m (`S-847cdb6f`, 3 papers): regret, instance_dependent — **poly gap**
- Delta: upper -1 vs lower 1 (poly_gap)
- K: upper 0.333333 vs lower 1 (poly_gap)
- T: upper 0.666667 vs lower 0·log^1 (poly_gap)
- best upper: `T**(2/3)*sum_subopt(Delta_i)/K**(2/3)` (limsup; inherited from genalti2026parameter Theorem (thr:adaptive_unknown_parameters))
- best lower: `(K - 1)*log(Delta**2*T/(K - 1))/(4*Delta)` (exact; inherited from lattimore2015ocucb Theorem 19); `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · bernoulli · knows M_ctx (`S-d8ffe5a0`, 3 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 30)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · bernoulli · knows M_ctx (`S-d8ffe5a0`, 3 papers): regret, instance_dependent — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `C_R*d_star*sqrt(T*log(Max(E, T/delta)))*(M_b + d_star*sqrt(B_mis*log(Max(E, 11*log(T/delta))))) + 2*M_b + 8*c_u*d_star*sqrt(B_mis*T)*log(11*M_b*log(T)/delta)` (exact; inherited from pacchiano2020regret Theorem A.6) [delta=1/T]
- best lower: `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## adversarial (adaptive) · combinatorial · bounded_pm1 · knows m · finite (`S-b8d93ea3`, 2 papers): hp_regret, worst_case — **poly gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `160*sqrt(T*d*(log(K) + log(1/delta)))` (exact; bacchiocchi2026efficient Theorem (thm:main)); `sqrt(T*d**2*m)` (O_tilde; maiti2025efficient Section E.6 (m-sets))
- best lower: `sqrt(T*d*(log(K) + log(1/delta)))` (Omega; inherited from bacchiocchi2026efficient Theorem (thm:lower-bound)); `sqrt(T*d*(log(K) + log(1/delta)))/549755813888` (exact; inherited from bacchiocchi2026efficient Theorem 1); `sqrt(T*d*log(1/delta))/131072` (exact; inherited from bacchiocchi2026efficient Proposition 3)
- relies on inherited bounds: True

## adversarial (adaptive) · K-armed · adversarial contexts · rewards in [0,1] (`S-8bb51c3a`, 2 papers): pseudo_regret, worst_case — **poly gap**
- K: upper 0.333333·log^0.333333 vs lower 0.5 (poly_gap)
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(K*S_max*log(K))**(1/3)*sqrt(log(N_Theta))` (O; bubeck2012survey Theorem (th:theta-regret))
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 30)
- relies on inherited bounds: True

## adversarial (adaptive) · combinatorial · semi_bandit feedback · rewards in [0,1] · knows m · finite (`S-0bbc7060`, 2 papers): expected_regret, worst_case — **poly gap**
- T: upper 0.5·log^1 vs lower 0.5 (log_gap)
- d: upper 0.5 vs lower 0 (poly_gap)
- best upper: `1.2*sqrt(T)*m*log(5/delta) + sqrt(T)*(2*sqrt(2)*sqrt(log(5/delta)) + 1.2) + 3*m*sqrt(T*d*(log(d/m) + 1)) + 2*sqrt(d*log(5/delta))*(sqrt(m) + m*sqrt(log(d/m) + 1)) + sqrt(T*d*m)*(log(5*d/delta) + 2) + sqrt(2)*sqrt(T*m*log(5/delta))*(sqrt(log(d/m) + 1) + 1)` (exact; inherited from neu2015importance Theorem 2) [delta=1/T]
- best lower: `sqrt(T)` (Omega; inherited from xu2025online Theorem 5)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · expert_advice · knows N_exp, context_distribution (`S-70f9e0be`, 2 papers): regret, worst_case — **poly gap**
- K: upper 0.5 vs lower 0 (poly_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `16*sqrt(2)*sqrt(K*T*log(4*N_exp*T**2/delta))` (exact; dudik2011efficient Theorem 4) [delta=1/T]; `K*log(K*N_exp/delta) + sqrt(K*T*log(N_exp*T/delta))` (O; inherited from dudik2011efficient Theorem 5) [delta=1/T]
- best lower: `Min(sqrt(K*T), N_exp + sqrt(T))` (Omega_tilde; inherited from erez2024real Theorem 2)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · expert_advice · knows N_exp (`S-a29e9fb4`, 2 papers): regret, worst_case — **poly gap**
- K: upper 0.5 vs lower 0 (poly_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `K*log(K*N_exp/delta) + sqrt(K*T*log(N_exp*T/delta))` (O; dudik2011efficient Theorem 5) [delta=1/T]
- best lower: `Min(sqrt(K*T), N_exp + sqrt(T))` (Omega_tilde; inherited from erez2024real Theorem 2)
- relies on inherited bounds: True

## stochastic · K-armed · graph_feedback feedback · rewards in [0,1] (`S-da43a994`, 2 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 0 (poly_gap)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- best upper: `(1 + pi**2/3)*sum_arms(Delta_i) + 8*sum_subopt(log(T)/Delta_i)` (exact; inherited from auer2002ucb1 Theorem 1); `sum_subopt(c_alpha/Delta_i + (alpha_ucb2 + 1)*(4*alpha_ucb2 + 1)*log(2*Delta_i**2*E*T)/(2*Delta_i))` (exact; inherited from auer2002ucb1 Theorem 2); `Delta_max*K*(1 + pi**2/3) + sum_subopt(6*log(T)/Delta_i)` (exact; inherited from chen2014combinatorial Equation (eq:mabnew), Section 3.2)
- best lower: `log(T)` (Omega; inherited from caron2012leveraging Theorem 1)
- relies on inherited bounds: True

## stochastic · structured_general · subgaussian · knows function_class, sigma (`S-aabf7362`, 2 papers): regret, worst_case — **poly gap**
- T: upper 1 vs lower 0·log^1 (poly_gap)
- best upper: `T*delta_mis + 2*T*eps_mis + 3*n_S + 2*sqrt(6)*sigma*sqrt(T*n_S*log(T))` (exact; inherited from hong2020latent Theorem 2)
- best lower: `log(T)` (Omega; inherited from salomon2011regret Proposition 10)
- relies on inherited bounds: True

## stochastic · K-armed · graph_feedback feedback · rewards in [0,1] (`S-ac6877fc`, 2 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 0 (poly_gap)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- best upper: `(1 + pi**2/3)*sum_arms(Delta_i) + 8*sum_subopt(log(T)/Delta_i)` (exact; inherited from auer2002ucb1 Theorem 1); `sum_subopt(c_alpha/Delta_i + (alpha_ucb2 + 1)*(4*alpha_ucb2 + 1)*log(2*Delta_i**2*E*T)/(2*Delta_i))` (exact; inherited from auer2002ucb1 Theorem 2); `Delta_max*K*(1 + pi**2/3) + sum_subopt(6*log(T)/Delta_i)` (exact; inherited from chen2014combinatorial Equation (eq:mabnew), Section 3.2)
- best lower: `log(T)` (Omega; inherited from caron2012leveraging Theorem 1)
- relies on inherited bounds: True

## stochastic · K-armed · subgaussian · K=2 (`S-f89b1b82`, 2 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- best upper: `sum_subopt(2/(Delta_i*rho))*log(T)` (limsup; inherited from jin2021mots Theorem 2); `sum_subopt(2/Delta_i)*log(T)` (limsup; inherited from jin2021mots Theorem 3); `C_sigma*(sum_arms(Delta_i) + sum_subopt(log(T)/Delta_i))` (O; inherited from wang2026mints Theorem 1)
- best lower: `log(T)/Delta_min` (liminf; inherited from garivier2016etc Theorem 3); `log(T)/(2*Delta_min)` (liminf; inherited from garivier2016etc Theorem 6); `log(Delta_min**2*T/2)/(4*Delta_min)` (exact; inherited from bubeck2013bounded Theorem 6)
- relies on inherited bounds: True

## stochastic · kernel_rkhs · Gaussian · knows S, gamma_T, kernel, nu_matern, sigma · hypercube (`S-90b13adb`, 2 papers): hp_regret, worst_case — **poly gap**
- T: upper 0.9·log^0.6 vs lower 0.7 (poly_gap)
- best upper: `S*sqrt(T*T**(d/(d + 2*nu_matern))*log(T)**(2*nu_matern/(d + 2*nu_matern))) + sqrt(T*T**(d/(d + 2*nu_matern))*(T**(d/(d + 2*nu_matern))*log(T)**(2*nu_matern/(d + 2*nu_matern)) + log(1/delta))*log(T)**(2*nu_matern/(d + 2*nu_matern)))` (O; inherited from chowdhury2017kernelized Theorem 3)
- best lower: `S**(d/(d + 2*nu_matern))*T**((d + nu_matern)/(d + 2*nu_matern))*(sigma**2*log(1/delta))**(nu_matern/(d + 2*nu_matern))` (Omega; inherited from cai2020lower Theorem 2)
- relies on inherited bounds: True

## adversarial (adaptive) · K-armed · graph_feedback feedback · rewards in [0,1] (`S-73377103`, 2 papers): pseudo_regret, worst_case — **poly gap**
- K: upper 0.5 vs lower 0 (poly_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `37*sqrt(K*T*q)/(1 - 1/q)` (exact; inherited from audibert2009moss Theorem 4); `sqrt(K*T)` (O; inherited from chen2025geometric Proposition 4); `A_u*sqrt(K)*M/c_alg + C_1*sqrt(K*T) + C_2*log(T + 1)` (exact; inherited from lee2024follow Theorem 4)
- best lower: `sqrt(T*alpha_G)` (Omega; inherited from alon2014nonstochastic Theorem 5)
- relies on inherited bounds: True

## adversarial (adaptive) · K-armed · graph_feedback feedback · rewards in [0,1] (`S-73377103`, 2 papers): expected_regret, worst_case — **poly gap**
- K: upper 0.5 vs lower 0 (poly_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `sqrt(K*T)` (O; inherited from lee2025revisiting Corollary 4.2); `sqrt(pi)*sqrt(K)/(2*m_lr) + sqrt(K*T)*(60*sqrt(pi)*m_lr + 5.7/m_lr) + (E**2 + 2*K/27)*log(T + 1)` (exact; inherited from lee2025revisiting Theorem 4.3); `ell_inf*(K + sqrt(K*T))` (O; inherited from chen2024scale Theorem 1)
- best lower: `sqrt(T*alpha_G)` (Omega; inherited from alon2014nonstochastic Theorem 5)
- relies on inherited bounds: True

## stochastic · K-armed · general_model_class · knows moment_bound (`S-f1811d29`, 2 papers): regret, instance_dependent — **poly gap**
- T: upper 1 vs lower 0·log^1 (poly_gap)
- best upper: `Min(T*mu_star, D_star*mu_star + T*eps_star + sqrt(D_star*T*mu_star))` (O; inherited from carpentier2026revealing Theorem 2)
- best lower: `sum_subopt(Delta_i/KL_i)*log(T)` (liminf; inherited from lai1985asymptotically Theorem 1)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows function_class (`S-0cca6cb1`, 2 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows function_class (`S-75301ad4`, 2 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · subgaussian · knows M_ctx, sigma (`S-074ca0e1`, 2 papers): regret, worst_case — **poly gap**
- T: upper 1 vs lower 0.5 (poly_gap)
- best upper: `T*delta_mis + 2*T*eps_mis + 3*n_S + 2*sqrt(6)*sigma*sqrt(T*n_S*log(T))` (exact; inherited from hong2020latent Theorem 2)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · rewards in [0,1] · finite (`S-8cc03cf0`, 2 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- d: upper 1 vs lower 1 (tight)
- best upper: `Delta_max*m_arms*(1 + pi**2/3) + sum_arms(12*L_size**2*a_max**2*log(T)/Delta_i_min)` (exact; inherited from chen2013combinatorial Section 4.3); `Delta_max*(pi**2*L*d/3 + d + 4*L**2*a_max**2*d*(L + 1)*log(T)/Delta_min**2)` (exact; inherited from gai2010combinatorial Theorem (c1:upperbound))
- best lower: `(d - m)*log(T)/(4*Delta)` (liminf; inherited from kveton2014matroid Theorem 4)
- relies on inherited bounds: True

## adversarial (adaptive) · K-armed · graph_feedback feedback · rewards in [0,1] (`S-101d26a7`, 2 papers): pseudo_regret, worst_case — **poly gap**
- K: upper 0.5 vs lower 0 (poly_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `37*sqrt(K*T*q)/(1 - 1/q)` (exact; inherited from audibert2009moss Theorem 4); `sqrt(K*T)` (O; inherited from chen2025geometric Proposition 4); `A_u*sqrt(K)*M/c_alg + C_1*sqrt(K*T) + C_2*log(T + 1)` (exact; inherited from lee2024follow Theorem 4)
- best lower: `sqrt(T*alpha_G)` (Omega; inherited from alon2014nonstochastic Theorem 5)
- relies on inherited bounds: True

## adversarial (adaptive) · K-armed · graph_feedback feedback · rewards in [0,1] (`S-101d26a7`, 2 papers): expected_regret, worst_case — **poly gap**
- K: upper 0.5 vs lower 0 (poly_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `sqrt(K*T)` (O; inherited from lee2025revisiting Corollary 4.2); `sqrt(pi)*sqrt(K)/(2*m_lr) + sqrt(K*T)*(60*sqrt(pi)*m_lr + 5.7/m_lr) + (E**2 + 2*K/27)*log(T + 1)` (exact; inherited from lee2025revisiting Theorem 4.3); `ell_inf*(K + sqrt(K*T))` (O; inherited from chen2024scale Theorem 1)
- best lower: `sqrt(T*alpha_G)` (Omega; inherited from alon2014nonstochastic Theorem 5)
- relies on inherited bounds: True

## adversarial (adaptive) · linear · bounded_pm1 · knows vartheta · convex body (`S-7435ae41`, 2 papers): pseudo_regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 6.1.1 (text after Proposition prop:bandit_lower_linear))
- relies on inherited bounds: True

## adversarial (oblivious) · linear · bounded_pm1 · knows vartheta · convex body (`S-984af66e`, 2 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 6.1.1 (text after Proposition prop:bandit_lower_linear))
- relies on inherited bounds: True

## stochastic · K-armed · adversarial contexts · rewards in [0,1] · knows function_class (`S-b45210c0`, 2 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] (`S-ee98f302`, 2 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] (`S-ee98f302`, 2 papers): regret, instance_dependent — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `C_R*d_star*sqrt(T*log(Max(E, T/delta)))*(M_b + d_star*sqrt(B_mis*log(Max(E, 11*log(T/delta))))) + 2*M_b + 8*c_u*d_star*sqrt(B_mis*T)*log(11*M_b*log(T)/delta)` (exact; inherited from pacchiano2020regret Theorem A.6) [delta=1/T]
- best lower: `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## stochastic · K-armed · subgaussian (`S-23a6a834`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper -1 vs lower 1 (poly_gap)
- K: upper 0.333333 vs lower 1 (poly_gap)
- T: upper 0.666667 vs lower 0·log^1 (poly_gap)
- best upper: `T**(2/3)*sum_subopt(Delta_i)/K**(2/3)` (limsup; inherited from genalti2026parameter Theorem (thr:adaptive_unknown_parameters))
- best lower: `(K - 1)*log(Delta**2*T/(K - 1))/(4*Delta)` (exact; inherited from lattimore2015ocucb Theorem 19); `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## stochastic · continuum_other · partial_monitoring feedback · rewards in [0,1] · second price auction (value after action) (`S-dddb045b`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `sqrt(T)*log(T)` (O; achddou2020efficient Theorem 5); `sqrt(T)*log(T)` (O; achddou2020efficient Theorem 5); `sqrt(T)*log(T)` (O; achddou2020efficient Theorem 5)
- best lower: `log(T)` (Omega; inherited from weed2015online Theorem 3)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · bernoulli · knows N_exp, context_distribution, function_class (`S-448da28f`, 1 papers): regret, instance_dependent — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `C_R*d_star*sqrt(T*log(Max(E, T/delta)))*(M_b + d_star*sqrt(B_mis*log(Max(E, 11*log(T/delta))))) + 2*M_b + 8*c_u*d_star*sqrt(B_mis*T)*log(11*M_b*log(T)/delta)` (exact; inherited from pacchiano2020regret Theorem A.6) [delta=1/T]
- best lower: `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · expert_advice · knows N_exp, function_class (`S-d6bb7e40`, 1 papers): regret, worst_case — **poly gap**
- K: upper 0.5 vs lower 0 (poly_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `K*log(N_exp*T/delta) + sqrt(K*T*log(N_exp*T/delta))` (O; agarwal2014taming Theorem 2) [delta=1/T]; `K*log(K*N_exp/delta) + sqrt(K*T*log(N_exp*T/delta))` (O; inherited from dudik2011efficient Theorem 5) [delta=1/T]
- best lower: `Min(sqrt(K*T), N_exp + sqrt(T))` (Omega_tilde; inherited from erez2024real Theorem 2)
- relies on inherited bounds: True

## adversarial (adaptive) · combinatorial · rewards in [0,1] · knows m · finite (`S-5f608dae`, 1 papers): hp_regret, worst_case — **poly gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `160*sqrt(T*d*(log(K) + log(1/delta)))` (exact; inherited from bacchiocchi2026efficient Theorem (thm:main)); `sqrt(T*d**2*m)` (O_tilde; inherited from maiti2025efficient Section E.6 (m-sets))
- best lower: `sqrt(T*d*(log(K) + log(1/delta)))` (Omega; bacchiocchi2026efficient Theorem (thm:lower-bound)); `sqrt(T*d*(log(K) + log(1/delta)))/549755813888` (exact; bacchiocchi2026efficient Theorem 1); `sqrt(T*d*log(K))/274877906944` (exact; bacchiocchi2026efficient Corollary 2)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · rewards in [0,1] · knows B · finite (`S-4a84b437`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- d: upper 1 vs lower 1 (tight)
- best upper: `Delta_max*m_arms*(1 + pi**2/3) + sum_arms(12*L_size**2*a_max**2*log(T)/Delta_i_min)` (exact; inherited from chen2013combinatorial Section 4.3); `Delta_max*(pi**2*L*d/3 + d + 4*L**2*a_max**2*d*(L + 1)*log(T)/Delta_min**2)` (exact; inherited from gai2010combinatorial Theorem (c1:upperbound))
- best lower: `m*(d - m)*log(T)/(4*Delta)` (liminf; inherited from kveton2014tight Proposition 1); `(d - m)*log(T)/(4*Delta)` (liminf; inherited from kveton2014matroid Theorem 4)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · rewards in [0,1] · knows B · finite (`S-5bf23b84`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5 vs lower 0 (poly_gap)
- best upper: `sqrt(B*T*U*d)` (O_tilde; benporat2025bandits Corollary (cor:bipartite-regret)); `sqrt(T*d*m)/gamma_alg` (O; inherited from zimmert2019beating Theorem 1)
- best lower: `sqrt(T)` (Omega; inherited from xu2025online Theorem 5)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · K=2 (`S-b24676d6`, 1 papers): regret, instance_dependent — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `C_R*d_star*sqrt(T*log(Max(E, T/delta)))*(M_b + d_star*sqrt(B_mis*log(Max(E, 11*log(T/delta))))) + 2*M_b + 8*c_u*d_star*sqrt(B_mis*T)*log(11*M_b*log(T)/delta)` (exact; inherited from pacchiano2020regret Theorem A.6) [delta=1/T]
- best lower: `1/eps_gap` (liminf; inherited from kobzar2022based Theorem 6); `1/eps_gap` (liminf; inherited from kobzar2022based Theorem 11)
- relies on inherited bounds: True

## stochastic · K-armed · heavy_tailed · knows eps_m, u_mom · K=2 (`S-bc5a1586`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- best upper: `sum_subopt(Delta_i + (u**(eps_m + 1)/Delta_i)**(1/eps_m)*(C_1*log(T*(Delta_i/u)**((eps_m + 1)/eps_m)/(2*C_1)) + 2*C_2))` (exact; inherited from wei2020minimax Theorem 8)
- best lower: `0.4*log(T)/Delta_min**(1/eps_m)` (liminf; bubeck2013heavy Theorem 2); `log(T)/Delta_min` (liminf; inherited from garivier2016etc Theorem 3); `log(T)/(2*Delta_min)` (liminf; inherited from garivier2016etc Theorem 6)
- relies on inherited bounds: True

## stochastic · kernel_rkhs · {bounded} · Gaussian · knows S, gamma_T, kernel, nu_matern, sigma · hypercube (`S-3dca91d3`, 1 papers): hp_regret, worst_case — **poly gap**
- T: upper 0.9·log^0.6 vs lower 0.7 (poly_gap)
- best upper: `S*sqrt(T*T**(d/(d + 2*nu_matern))*log(T)**(2*nu_matern/(d + 2*nu_matern))) + sqrt(T*T**(d/(d + 2*nu_matern))*(T**(d/(d + 2*nu_matern))*log(T)**(2*nu_matern/(d + 2*nu_matern)) + log(1/delta))*log(T)**(2*nu_matern/(d + 2*nu_matern)))` (O; inherited from chowdhury2017kernelized Theorem 3)
- best lower: `S**(d/(d + 2*nu_matern))*T**((d + nu_matern)/(d + 2*nu_matern))*(sigma**2*log(1/delta))**(nu_matern/(d + 2*nu_matern))` (Omega; cai2020lower Theorem 2)
- relies on inherited bounds: True

## stochastic · continuum_other · full_information feedback · {bounded,lipschitz,local_smoothness_at_optimum} · general_model_class · bilateral trade · M=2, d=1 (`S-5def1fd4`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0·log^1 (poly_gap)
- best upper: `8*sqrt(pi)*sqrt(T - 1) + 1` (exact; inherited from cesari2024trading Theorem 6)
- best lower: `log(T)` (Omega; cesari2024trading Theorem 2)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · graph_feedback feedback · rewards in [0,1] · switching_cost (`S-99eecd4b`, 1 papers): regret, worst_case — **poly gap**
- K: upper 0·log^0.333333 vs lower 0 (poly_gap)
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(D_obs*log(K))**(1/3)` (exact; inherited from cesari2026action Theorem 3); `Min(T, 5*T**(2/3)*(gamma_dom*log(K))**(1/3))` (exact; inherited from cesari2026action Theorem 1)
- best lower: `sqrt(T)/4` (exact; cesari2026action Theorem 1)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · graph_feedback feedback · rewards in [0,1] · switching_cost (`S-6dbcf35e`, 1 papers): regret, worst_case — **poly gap**
- K: upper 0·log^0.333333 vs lower 0 (poly_gap)
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(D_obs*log(K))**(1/3)` (exact; cesari2026action Theorem 3); `Min(T, 5*T**(2/3)*(gamma_dom*log(K))**(1/3))` (exact; cesari2026action Theorem 1)
- best lower: `sqrt(T)/4` (exact; inherited from cesari2026action Theorem 1)
- relies on inherited bounds: True

## adversarial (adaptive) · combinatorial · rewards in [0,1] · knows m · finite (`S-78b47e28`, 1 papers): hp_regret, worst_case — **poly gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `160*sqrt(T*d*(log(K) + log(1/delta)))` (exact; inherited from bacchiocchi2026efficient Theorem (thm:main)); `sqrt(T*d**2*m)` (O_tilde; inherited from maiti2025efficient Section E.6 (m-sets))
- best lower: `sqrt(T*d*(log(K) + log(1/delta)))` (Omega; inherited from bacchiocchi2026efficient Theorem (thm:lower-bound)); `sqrt(T*d*(log(K) + log(1/delta)))/549755813888` (exact; inherited from bacchiocchi2026efficient Theorem 1); `sqrt(T*d*log(1/delta))/131072` (exact; inherited from bacchiocchi2026efficient Proposition 3)
- relies on inherited bounds: True

## thresholding · stochastic · K-armed · {monotone} · rewards in [0,1] (`S-4c6ff0f5`, 1 papers): simple_regret, worst_case — **poly gap**
- K: upper 0.5·log^0.5 vs lower 0·log^0.5 (poly_gap)
- T: upper -0.5 vs lower -0.5 (tight)
- best upper: `sqrt(K*log(K)/T)` (O; inherited from cheshire2020influence Theorem 1); `sqrt(K*log(2*K/delta)/T)` (exact; inherited from cheshire2020influence Proposition 2); `7*sqrt(K*log(2*K)/T)/2` (exact; inherited from cheshire2020influence Proposition 3)
- best lower: `sqrt(log(K)/T)` (Omega; cheshire2020influence Theorem 2)
- relies on inherited bounds: True

## thresholding · stochastic · K-armed · {concave_means} · subgaussian · knows sigma (`S-92441a4b`, 1 papers): simple_regret, worst_case — **poly gap**
- K: upper 0.5·log^0.5 vs lower 0·log^0.025 (poly_gap)
- T: upper -0.5 vs lower -0.5 (tight)
- best upper: `2*sqrt(K*sigma**2*log(2*K/delta)/T)` (exact; inherited from cheshire2020influence Proposition 2); `7*sqrt(K*sigma**2*log(2*K)/T)` (exact; inherited from cheshire2020influence Proposition 3)
- best lower: `sqrt(2)*sqrt(sigma**2/T)*sqrt(Max(2, log(log(K) - 1)))/32` (exact; cheshire2020influence Proposition 9); `sqrt(log(log(K))/T)` (Omega; inherited from cheshire2020influence Theorem 4)
- relies on inherited bounds: True

## stochastic · K-armed · bounded_pm1 · K=2 (`S-d334c58a`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- best upper: `sum_subopt(2/(Delta_i*rho))*log(T)` (limsup; inherited from jin2021mots Theorem 2); `sum_subopt(2/Delta_i)*log(T)` (limsup; inherited from jin2021mots Theorem 3); `C_sigma*(sum_arms(Delta_i) + sum_subopt(log(T)/Delta_i))` (O; inherited from wang2026mints Theorem 1)
- best lower: `1/eps_gap` (liminf; inherited from kobzar2022based Theorem 6); `1/eps_gap` (liminf; inherited from kobzar2022based Theorem 11)
- relies on inherited bounds: True

## corrupted stochastic · linear (finite actions) · adversarial contexts · conditionally_subgaussian · time_varying_action_sets · knows C, sigma · finite (`S-e2f99528`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.75 vs lower 0.5·log^0.5 (poly_gap)
- d: upper 0.5 vs lower 0.5 (poly_gap)
- best upper: `C*T**(1/4)*d**(3/2) + T**(3/4)*sqrt(d)*(C + 1)` (O_tilde; inherited from ding2021robust Remark 1)
- best lower: `sqrt(T*d*log(n_act)*log(T/d))` (Omega; inherited from li2019nearlyminimax Theorem 2); `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 10); `d*sqrt(T*eps_c*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 21)
- relies on inherited bounds: True

## corrupted stochastic · linear (finite actions) · adversarial contexts · conditionally_subgaussian · time_varying_action_sets · knows C, sigma · finite (`S-efbae98f`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.75 vs lower 0.5·log^0.5 (poly_gap)
- d: upper 0.5 vs lower 0.5 (poly_gap)
- best upper: `C*T**(1/4)*d**(3/2) + T**(3/4)*sqrt(d)*(C + 1)` (O_tilde; inherited from ding2021robust Remark 1)
- best lower: `sqrt(T*d*log(n_act)*log(T/d))` (Omega; inherited from li2019nearlyminimax Theorem 2); `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 10); `d*sqrt(T*eps_c*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 21)
- relies on inherited bounds: True

## corrupted stochastic · linear (finite actions) · adversarial contexts · conditionally_subgaussian · time_varying_action_sets · knows sigma · finite (`S-9142adaf`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.75 vs lower 0.5·log^0.5 (poly_gap)
- d: upper 0.5 vs lower 0.5 (poly_gap)
- best upper: `C*T**(1/4)*d**(3/2) + T**(3/4)*sqrt(d)*(C + 1)` (O_tilde; ding2021robust Remark 1)
- best lower: `sqrt(T*d*log(n_act)*log(T/d))` (Omega; inherited from li2019nearlyminimax Theorem 2); `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 10); `d*sqrt(T*eps_c*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 21)
- relies on inherited bounds: True

## corrupted stochastic · linear (finite actions) · adversarial contexts · conditionally_subgaussian · time_varying_action_sets · knows sigma · finite (`S-966760b7`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.75 vs lower 0.5·log^0.5 (poly_gap)
- d: upper 0.5 vs lower 0.5 (poly_gap)
- best upper: `C*T**(1/4)*d**(3/2) + T**(3/4)*sqrt(d)*(C + 1)` (O_tilde; ding2021robust Remark 1)
- best lower: `sqrt(T*d*log(n_act)*log(T/d))` (Omega; inherited from li2019nearlyminimax Theorem 2); `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 10); `d*sqrt(T*eps_c*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · bernoulli · expert_advice · knows N_exp, context_distribution, function_class (`S-496d1f16`, 1 papers): regret, worst_case — **poly gap**
- K: upper 0.5 vs lower 0 (poly_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `K*log(K*N_exp/delta) + sqrt(K*T*log(N_exp*T/delta))` (O; inherited from dudik2011efficient Theorem 5) [delta=1/T]; `16*sqrt(2)*sqrt(K*T*log(4*N_exp*T**2/delta))` (exact; inherited from dudik2011efficient Theorem 4) [delta=1/T]; `K*log(N_exp*T/delta) + sqrt(K*T*log(N_exp*T/delta))` (O; inherited from agarwal2014taming Theorem 2) [delta=1/T]
- best lower: `Min(sqrt(K*T), N_exp + sqrt(T))` (Omega_tilde; erez2024real Theorem 2)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · subgaussian · expert_advice (`S-69a36924`, 1 papers): regret, worst_case — **poly gap**
- K: upper 0.5 vs lower 0 (poly_gap)
- T: upper 0.5·log^1 vs lower 0.5 (log_gap)
- best upper: `tau*sqrt(K*T*d_N)*log(K*T/delta)` (O; foster2019model Proposition 14) [delta=1/T]
- best lower: `Min(sqrt(K*T), N_exp + sqrt(T))` (Omega_tilde; inherited from erez2024real Theorem 2)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · expert_advice (`S-0ba3904b`, 1 papers): regret, worst_case — **poly gap**
- K: upper 0.5 vs lower 0 (poly_gap)
- T: upper 0.5·log^1 vs lower 0.5 (log_gap)
- best upper: `tau*sqrt(K*T*d_N)*log(K*T/delta)` (O; inherited from foster2019model Proposition 14) [delta=1/T]
- best lower: `Min(sqrt(K*T), N_exp + sqrt(T))` (Omega_tilde; inherited from erez2024real Theorem 2)
- relies on inherited bounds: True

## stochastic · linear · adversarial contexts · bounded_pm1 · time_varying_action_sets · knows S · arbitrary compact (`S-8bda3bd1`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5·log^0.55 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T)*d*delta + d*sqrt(T*log(T)*log(1/delta))*log(log(T/delta))` (O; inherited from li2019tight Theorem 2)
- best lower: `sqrt(T*d)` (Omega; inherited from chu2011suplinucb Theorem 2)
- relies on inherited bounds: True

## adversarial · combinatorial · cross_learning feedback · stochastic contexts · rewards in [0,1] · knows loss_range, m · finite · other auction (value before action) (`S-0b1e34c4`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*m**2*log(1/eps_bid)**(1/3)/eps_bid + m**4*log(1/eps_bid)/eps_bid**3` (O; golrezaei2026learning Theorem 3.4)
- best lower: `sqrt(T)*m` (Omega; inherited from golrezaei2026learning Theorem 3.5)
- relies on inherited bounds: True

## stochastic · linear · adversarial contexts · conditionally_subgaussian · time_varying_action_sets · knows L_feat, sigma · arbitrary compact (`S-e57682b3`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5·log^1 vs lower 0.5·log^0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T)*d*log(T)` (O; hanna2021solving Lemma 1)
- best lower: `sqrt(T*d*log(n_act)*log(T/d))` (Omega; inherited from li2019nearlyminimax Theorem 2); `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 10); `d*sqrt(T*eps_c*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 21)
- relies on inherited bounds: True

## stochastic · linear · stochastic contexts · conditionally_subgaussian · time_varying_action_sets · arbitrary compact (`S-a06d8138`, 1 papers): regret, worst_case — **poly gap**
- T: upper 1·log^1 vs lower 0.5 (poly_gap)
- best upper: `c_alg*(T*sqrt(d)*eps_mis*log(T) + d*sqrt(T*log(T/delta)))` (exact; hanna2022contexts Theorem 6) [delta=1/T]
- best lower: `sqrt(T*d)/8` (exact; inherited from kim2022squeeze Theorem 5.6)
- relies on inherited bounds: True

## adversarial (oblivious) · linear · bounded_pm1 · convex body (`S-1b352b67`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 6.1.1 (text after Proposition prop:bandit_lower_linear))
- relies on inherited bounds: True

## stochastic · K-armed · partial_monitoring feedback · rewards in [0,1] (`S-0e594fcb`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · structured_general · adversarial contexts · subgaussian · knows sigma (`S-5e07f37a`, 1 papers): regret, worst_case — **poly gap**
- T: upper 1 vs lower 0·log^1 (poly_gap)
- best upper: `T*delta_mis + 2*T*eps_mis + 3*n_S + 2*sqrt(6)*sigma*sqrt(T*n_S*log(T))` (exact; hong2020latent Theorem 2)
- best lower: `log(T)` (Omega; inherited from salomon2011regret Proposition 10)
- relies on inherited bounds: True

## adversarial · structured_general · bernoulli · time_varying_action_sets · finite (`S-e64dd016`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.75·log^0.5 vs lower 0.5 (poly_gap)
- best upper: `T**(3/4)*sqrt(log(T))` (O; huang2024quantum Theorem 1)
- best lower: `sqrt(T*d_eff)` (Omega; inherited from kock2026spectral Theorem 7)
- relies on inherited bounds: True

## stochastic · K-armed · adversarial contexts · rewards in [0,1] · knows function_class, sigma_std (`S-14451ce3`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · bounded_pm1 · knows L_feat, S, sigma (`S-6cbbe972`, 1 papers): regret, worst_case — **poly gap**
- T: upper 1 vs lower 0.5 (poly_gap)
- best upper: `T*delta_mis + 2*T*eps_mis + 3*n_S + 2*sqrt(6)*sqrt(T*n_S*log(T))` (exact; inherited from hong2020latent Theorem 2)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · conditionally_subgaussian · knows d_eff, sigma · finite (`S-4b1460fd`, 1 papers): regret, worst_case — **poly gap**
- K: upper 0.5 vs lower 0 (poly_gap)
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 0 vs lower 0.5 (unresolved)
- best upper: `Min(K*sqrt(T)/d, sqrt(T)*d + T*sqrt(d)*eps_star)` (O_tilde; inherited from pacchiano2020model Theorem 6.1); `32*K**2*log(2*T**2*d/delta)/(1 - p_c)**2 + 4*sqrt(T)/(K - 1) + 4*delta + 8*sqrt(K*T)*(1 + sigma*sqrt(log(T/delta))/p_c) + 2*sqrt(2)*sqrt(T*log(2/delta))` (exact; inherited from kim2025linear Theorem 5) [delta=1/T]
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · rewards in [0,1] · knows m · finite (`S-8c67ecaa`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5 vs lower 0 (poly_gap)
- best upper: `sqrt(T*d*m)/gamma_alg` (O; inherited from zimmert2019beating Theorem 1); `sqrt(2)*q*sqrt(T*d*m/(q - 1))` (exact; inherited from audibert2012regret Theorem 4); `2*sqrt(2)*sqrt(T*d*m)` (exact; inherited from audibert2012regret Theorem 4)
- best lower: `sqrt(T)` (Omega; inherited from xu2025online Theorem 5)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · rewards in [0,1] · knows m · finite (`S-8c67ecaa`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- d: upper 1 vs lower 1 (tight)
- best upper: `Delta_max*m_arms*(1 + pi**2/3) + sum_arms(12*L_size**2*a_max**2*log(T)/Delta_i_min)` (exact; inherited from chen2013combinatorial Section 4.3); `Delta_max*(pi**2*L*d/3 + d + 4*L**2*a_max**2*d*(L + 1)*log(T)/Delta_min**2)` (exact; inherited from gai2010combinatorial Theorem (c1:upperbound))
- best lower: `(d - m)*log(T)/(4*Delta)` (liminf; inherited from kveton2014matroid Theorem 4)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · bernoulli · knows m, reward_family · finite (`S-2b2bc95c`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- d: upper 1 vs lower 1 (tight)
- best upper: `Delta_max*m_arms*(1 + pi**2/3) + sum_arms(12*L_size**2*a_max**2*log(T)/Delta_i_min)` (exact; inherited from chen2013combinatorial Section 4.3); `Delta_max*(pi**2*L*d/3 + d + 4*L**2*a_max**2*d*(L + 1)*log(T)/Delta_min**2)` (exact; inherited from gai2010combinatorial Theorem (c1:upperbound))
- best lower: `(d - m)*log(T)/(4*Delta)` (liminf; kveton2014matroid Theorem 4)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · bernoulli · knows m · finite (`S-fa365a90`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- d: upper 1 vs lower 1 (tight)
- best upper: `Delta_max*m_arms*(1 + pi**2/3) + sum_arms(12*L_size**2*a_max**2*log(T)/Delta_i_min)` (exact; inherited from chen2013combinatorial Section 4.3); `Delta_max*(pi**2*L*d/3 + d + 4*L**2*a_max**2*d*(L + 1)*log(T)/Delta_min**2)` (exact; inherited from gai2010combinatorial Theorem (c1:upperbound))
- best lower: `m*(d - m)*log(T)/(4*Delta)` (liminf; kveton2014tight Proposition 1)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · bernoulli · knows m · finite (`S-c2a4cb89`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5 vs lower 0 (poly_gap)
- best upper: `sqrt(T*d*m)` (O; inherited from chen2025note Theorem 1); `sqrt(T*d*m)` (O; inherited from chen2026further Theorem 3); `sqrt(T*d*m)/gamma_alg` (O; inherited from zimmert2019beating Theorem 1)
- best lower: `sqrt(T)` (Omega; inherited from xu2025online Theorem 5)
- relies on inherited bounds: True

## stochastic · structured_general · subgaussian · knows function_class, sigma · K=2 (`S-c4411246`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (log_gap)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0 (log_gap)
- best upper: `log(T)` (O; lattimore2014bounded Theorem 10); `4*Delta_max*(alpha_ucb - 1)/(alpha_ucb - 2) + sum_arms(Delta_i) + sum_subopt(8*alpha_ucb*sigma**2*log(T)/Delta_i)` (exact; inherited from lattimore2014bounded Theorem 2)
- best lower: `1/(8*theta_0)` (exact; inherited from lattimore2014bounded Theorem 8)
- relies on inherited bounds: True

## stochastic · structured_general · subgaussian · knows function_class, sigma · K=2 (`S-c4411246`, 1 papers): regret, worst_case — **poly gap**
- T: upper 1 vs lower 0.5 (poly_gap)
- best upper: `T*delta_mis + 2*T*eps_mis + 3*n_S + 2*sqrt(6)*sigma*sqrt(T*n_S*log(T))` (exact; inherited from hong2020latent Theorem 2)
- best lower: `sqrt(T)/sqrt(pi)` (liminf; inherited from kobzar2022based Corollary 5)
- relies on inherited bounds: True

## stochastic · structured_general · semi_bandit feedback · bernoulli (`S-976b856c`, 1 papers): regret, worst_case — **poly gap**
- K: upper 0 vs lower 0.5 (poly_gap)
- T: upper 0.75·log^0.5 vs lower 0.5 (poly_gap)
- best upper: `T**(3/4)*sqrt(log(T))` (O; inherited from huang2024quantum Theorem 1)
- best lower: `sqrt(2)*sqrt(K*T)/32` (exact; lattimore2014optimal Theorem 12)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows N_exp, function_class (`S-b4cf3653`, 1 papers): regret, instance_dependent — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `C_R*d_star*sqrt(T*log(Max(E, T/delta)))*(M_b + d_star*sqrt(B_mis*log(Max(E, 11*log(T/delta))))) + 2*M_b + 8*c_u*d_star*sqrt(B_mis*T)*log(11*M_b*log(T)/delta)` (exact; inherited from pacchiano2020regret Theorem A.6) [delta=1/T]
- best lower: `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## stochastic · continuum_other · partial_monitoring feedback · adversarial contexts · noise_free · knows s_sparse · posted price · s_sparse=1 (`S-fe889638`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0·log^0.045 vs lower 0 (tight)
- d: upper 1·log^0.955 vs lower 0.5 (poly_gap)
- best upper: `d*log(d) + d*log(log(T))` (O; inherited from liu2021optimal Theorem 2.5)
- best lower: `sqrt(d)` (Omega; liu2021optimal Claim 4.7)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · partial_monitoring feedback · rewards in [0,1] · knows loss_range (`S-15db8e90`, 1 papers): hp_regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 4*sqrt(log(3/delta)) + 1) + T**(1/3)*(2*sqrt(log(M_size)*log(3/delta)) + sqrt(log(M_size)) + 4*log(3/delta)) + 2*sqrt(log(M_size))*log(3/delta)` (exact; inherited from skalse2026online Theorem 3)
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · partial_monitoring feedback · rewards in [0,1] · knows S_T, loss_range (`S-389f1a6d`, 1 papers): hp_regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 4*sqrt(log(3/delta)) + 1) + T**(1/3)*(2*sqrt(log(M_size)*log(3/delta)) + sqrt(log(M_size)) + 4*log(3/delta)) + 2*sqrt(log(M_size))*log(3/delta)` (exact; inherited from skalse2026online Theorem 3)
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## adversarial (oblivious) · linear · bounded_pm1 · unit ball (`S-89c3b8ec`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 6.1.1 (text after Proposition prop:bandit_lower_linear))
- relies on inherited bounds: True

## corrupted stochastic · K-armed · rewards in [0,1] (`S-2d3da471`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (log_gap)
- K: upper 2 vs lower 1 (poly_gap)
- T: upper 0·log^2 vs lower 0·log^1 (log_gap)
- best upper: `sum_subopt((C*K*log(K*T/delta) + log(T))*log(K*T/delta)/Delta_i)` (O; lykouris2018corruption Theorem 3) [delta=1/T]
- best lower: `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · rewards in [0,1] · knows m, reward_family · finite (`S-4c06399d`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- d: upper 1 vs lower 1 (tight)
- best upper: `Delta_max*m_arms*(1 + pi**2/3) + sum_arms(12*L_size**2*a_max**2*log(T)/Delta_i_min)` (exact; inherited from chen2013combinatorial Section 4.3); `Delta_max*(pi**2*L*d/3 + d + 4*L**2*a_max**2*d*(L + 1)*log(T)/Delta_min**2)` (exact; inherited from gai2010combinatorial Theorem (c1:upperbound))
- best lower: `m*(d - m)*log(T)/(4*Delta)` (liminf; inherited from kveton2014tight Proposition 1); `(d - m)*log(T)/(4*Delta)` (liminf; inherited from kveton2014matroid Theorem 4)
- relies on inherited bounds: True

## stochastic · K-armed · bernoulli · K=2 (`S-0d35db26`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- best upper: `46*sum_subopt(Max(1, log(Delta_i**2*T/2))/Delta_i)` (exact; inherited from audibert2009moss Theorem 6); `(1 + pi**2/3)*sum_arms(Delta_i) + 8*sum_subopt(log(T)/Delta_i)` (exact; inherited from auer2002ucb1 Theorem 1); `sum_subopt(c_alpha/Delta_i + (alpha_ucb2 + 1)*(4*alpha_ucb2 + 1)*log(2*Delta_i**2*E*T)/(2*Delta_i))` (exact; inherited from auer2002ucb1 Theorem 2)
- best lower: `1/eps_gap` (liminf; inherited from kobzar2022based Theorem 6); `1/eps_gap` (liminf; inherited from kobzar2022based Theorem 11)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · conditionally_subgaussian · finite (`S-70f62f23`, 1 papers): regret, worst_case — **poly gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `Min(K*sqrt(T)/d, sqrt(T)*d + T*sqrt(d)*eps_star)` (O_tilde; pacchiano2020model Theorem 6.1); `2*sqrt(2)*sqrt(T*d*log(T)*Max(128*d*log(T)*log(T**2/delta), 64*log(T**2/delta)**2/9))` (exact; inherited from dani2008stochastic Theorem 2) [delta=1/T]
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · continuum_other · general_model_class · other auction (value before action) (`S-5b181ae8`, 1 papers): regret, worst_case — **poly gap**
- K: upper 1.66667 vs lower 0 (poly_gap)
- T: upper 0.666667 vs lower 0.666667 (log_gap)
- best upper: `K**(5/3)*T**(2/3)` (O_tilde; potfer2025comparing Theorem (theorem : explore then commit guarantee)); `K**(5/3)*T**(2/3)` (O_tilde; potfer2025comparing Theorem (theorem : instance dependant bounds uniform))
- best lower: `T**(2/3)` (Omega; potfer2025comparing Theorem (thm : uniform price auction lower bound regret))
- relies on inherited bounds: False

## stochastic · continuum_other · general_model_class · knows N · other auction (value before action) (`S-24ca1cc0`, 1 papers): regret, worst_case — **poly gap**
- K: upper 1.66667 vs lower 0 (poly_gap)
- T: upper 0.666667 vs lower 0.666667 (log_gap)
- best upper: `K**(5/3)*T**(2/3)` (O_tilde; inherited from potfer2025comparing Theorem (theorem : explore then commit guarantee)); `K**(5/3)*T**(2/3)` (O_tilde; inherited from potfer2025comparing Theorem (theorem : instance dependant bounds uniform))
- best lower: `T**(2/3)` (Omega; inherited from potfer2025comparing Theorem (thm : uniform price auction lower bound regret))
- relies on inherited bounds: True

## stochastic · K-armed · graph_feedback feedback · Gaussian · knows sigma (`S-3921cb36`, 1 papers): regret, worst_case — **poly gap**
- Delta: upper 0 vs lower 0 (tight)
- K: upper 0.5 vs lower 0 (poly_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `sqrt(K*T) + sum_subopt(Delta_i)` (O; inherited from jin2021mots Theorem 1); `C_2*sqrt(K*T)` (exact; inherited from lattimore2015ocucb Theorem 2); `sqrt(K*T) + sum_subopt(Delta_i)` (O; inherited from jin2021mots Theorem 4)
- best lower: `sqrt(T)/80` (exact; qi2025graph Theorem 8)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · adversarial contexts · bernoulli · time_varying_action_sets · knows beta_holder · finite (`S-5ec8192f`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.8·log^1 vs lower 0.5 (poly_gap)
- best upper: `4*B*M_es*N_cl**2*T**((2*beta_holder + 2)/(3*beta_holder + 2))*log(T)/c_min` (O; qu2021context Theorem 2)
- best lower: `Min(T*m, sqrt(T*d*m))/20` (exact; inherited from kveton2014tight Proposition 2)
- relies on inherited bounds: True

## stochastic · K-armed · bounded_pm1 · delayed_feedback (`S-f726ee5a`, 1 papers): regret, instance_dependent — **poly gap**
- K: upper 0.5 vs lower 1 (poly_gap)
- T: upper 0.5·log^0.5 vs lower 0·log^1 (poly_gap)
- best upper: `Ed_max*log(T) + sqrt(T*n_dim*log(K*T))` (O; schlisselberg2026near Theorem E.7); `Ed_max*sqrt(K)*log(T) + K**(3/2)*log(T)**2*log(log(K)) + sqrt(K*T*log(K*T))` (O; inherited from schlisselberg2026near Theorem (thm:lossDependGeneral))
- best lower: `sum_subopt(Delta_i/kl(mu_i/R_max, mu_star/R_max))*log(T)` (liminf; inherited from romano2022multi Theorem 1)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · partial_monitoring feedback · adversarial contexts · rewards in [0,1] (`S-3f20d599`, 1 papers): hp_regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 4*sqrt(log(3/delta)) + 1) + T**(1/3)*(2*sqrt(log(M_size)*log(3/delta)) + sqrt(log(M_size)) + 4*log(3/delta)) + 2*sqrt(log(M_size))*log(3/delta)` (exact; skalse2026online Theorem 3)
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## nonstationary_switching · K-armed · adversarial contexts · bernoulli · knows function_class (`S-ddd991a1`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 30)
- relies on inherited bounds: True

## general_identification · stochastic · K-armed · subgaussian · knows Delta_lower_bound, sigma (`S-efd72228`, 1 papers): sample_complexity, worst_case — **poly gap**
- Delta: upper 2 vs lower 0 (poly_gap)
- d: upper 0.5 vs lower 0 (poly_gap)
- best upper: `K + log(n_groups/delta)/theta_bal + sigma**2*(K*log(K/delta) + sqrt(d)*log(n_groups)/theta_bal + sqrt(K*d*n_groups*log(K/delta)))/Delta_sep**2 + sigma**2*(sqrt(d) + log(log(K/delta)))*log(n_groups/delta)/(Delta_sep**2*theta_bal)` (O; thuot2024active Theorem 4.1)
- best lower: `K*sigma**2*kl(1 - delta, delta/K)/Delta_sep**2` (exact; thuot2024active Lemma B.1)
- relies on inherited bounds: False

## nonstationary_drifting · linear · adversarial contexts · conditionally_subgaussian · time_varying_action_sets · knows L_feat, Lambda_T, S, V_T, sigma · arbitrary compact (`S-ea34a050`, 1 papers): regret, data_dependent — **poly gap**
- T: upper 0.8 vs lower 0.666667 (poly_gap)
- d: upper 0.8 vs lower 0.666667 (poly_gap)
- best upper: `Lambda_T**(2/5)*T**(2/5)*V_T**(1/5)*d**(4/5) + T**(7/10)*d**(2/5) + T**(2/3)*V_T**(1/3)*d**(2/3)` (O_tilde; inherited from wang2024variance Theorem 12)
- best lower: `sqrt(T*V_T) + Min(Lambda_T, Lambda_T**(1/3)*T**(1/3)*V_T**(1/3)*d**(2/3))` (Omega; inherited from wang2025variance Theorem 4.1)
- relies on inherited bounds: True

## nonstationary_drifting · linear · adversarial contexts · conditionally_subgaussian · time_varying_action_sets · knows L_feat, S, sigma · arbitrary compact (`S-3bdd88c7`, 1 papers): regret, data_dependent — **poly gap**
- T: upper 0.8 vs lower 0.666667 (poly_gap)
- d: upper 0.8 vs lower 0.666667 (poly_gap)
- best upper: `Lambda_T**(2/5)*T**(2/5)*V_T**(1/5)*d**(4/5) + T**(7/10)*d**(2/5) + T**(2/3)*V_T**(1/3)*d**(2/3)` (O_tilde; wang2024variance Theorem 12)
- best lower: `sqrt(T*V_T) + Min(Lambda_T, Lambda_T**(1/3)*T**(1/3)*V_T**(1/3)*d**(2/3))` (Omega; inherited from wang2025variance Theorem 4.1)
- relies on inherited bounds: True

## nonstationary_drifting · linear · adversarial contexts · bounded_pm1 · time_varying_action_sets · knows L_feat, Lambda_T, S, V_T (`S-c60437a7`, 1 papers): regret, data_dependent — **poly gap**
- T: upper 0.8 vs lower 0.666667 (poly_gap)
- d: upper 0.8 vs lower 0.666667 (poly_gap)
- best upper: `Lambda_T**(2/5)*T**(2/5)*V_T**(1/5)*d**(4/5) + T**(7/10)*d**(2/5) + T**(2/3)*V_T**(1/3)*d**(2/3)` (O_tilde; inherited from wang2025variance Theorem A.1)
- best lower: `sqrt(T*V_T) + Min(Lambda_T, Lambda_T**(1/3)*T**(1/3)*V_T**(1/3)*d**(2/3))` (Omega; inherited from wang2025variance Theorem 4.1)
- relies on inherited bounds: True

## nonstationary_drifting · linear · adversarial contexts · bounded_pm1 · time_varying_action_sets · knows L_feat, S (`S-4b0442af`, 1 papers): regret, data_dependent — **poly gap**
- T: upper 0.8 vs lower 0.666667 (poly_gap)
- d: upper 0.8 vs lower 0.666667 (poly_gap)
- best upper: `Lambda_T**(2/5)*T**(2/5)*V_T**(1/5)*d**(4/5) + T**(7/10)*d**(2/5) + T**(2/3)*V_T**(1/3)*d**(2/3)` (O_tilde; wang2025variance Theorem A.1)
- best lower: `sqrt(T*V_T) + Min(Lambda_T, Lambda_T**(1/3)*T**(1/3)*V_T**(1/3)*d**(2/3))` (Omega; inherited from wang2025variance Theorem 4.1)
- relies on inherited bounds: True

## stochastic · continuum_other · partial_monitoring feedback · {bounded} · bernoulli · second price auction (value after action) (`S-39f42037`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `sqrt(T)*log(T)` (O; inherited from achddou2020efficient Theorem 5); `sqrt(T)*log(T)` (O; inherited from achddou2020efficient Theorem 5); `sqrt(T)*log(T)` (O; inherited from achddou2020efficient Theorem 5)
- best lower: `log(T)` (Omega; weed2015online Theorem 3)
- relies on inherited bounds: True

## nonstationary_drifting · K-armed · rewards in [0,1] · knows Lambda_T, V_T (`S-f4898025`, 1 papers): dynamic_regret, data_dependent — **poly gap**
- K: upper 0.666667 vs lower 0 (poly_gap)
- T: upper 0.666667 vs lower 0.666667 (log_gap)
- best upper: `sqrt(K*T*V_T) + (K**2*Lambda_T*T*V_T)**(1/3)` (O_tilde; wei2017tracking Theorem 3.1)
- best lower: `sqrt(T*V_T) + (Lambda_T*T*V_T)**(1/3)` (Omega; wei2017tracking Theorem 4.3)
- relies on inherited bounds: False

## nonstationary_drifting · K-armed · subgaussian · knows V_T (`S-e629bc7e`, 1 papers): dynamic_regret, worst_case — **poly gap**
- K: upper 0.333333 vs lower 0.5 (poly_gap)
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(K*V_T)**(1/3)` (O; wei2021nonstationary Theorem 3); `T**(2/3)*(K*V_T)**(1/3)` (O; wei2021nonstationary Theorem 5)
- best lower: `sqrt(K*T)` (Omega; inherited from suk2024adaptive Theorem 9)
- relies on inherited bounds: True

## adversarial (adaptive) · K-armed · stochastic contexts · rewards in [0,1] · expert_advice · knows N_exp, function_class (`S-973e68b6`, 1 papers): expected_regret, worst_case — **poly gap**
- T: upper 0.8 vs lower 0.5 (poly_gap)
- best upper: `T**(4/5)*(K**(2/3)*log(N_exp)**(1/3) + K*sqrt(log(K)))` (O; wu2024oracle Theorem 18)
- best lower: `sqrt(K*T)/18` (exact; inherited from eldowa2023information Theorem 8)
- relies on inherited bounds: True

## stochastic · linear · adversarial contexts · subgaussian · time_varying_action_sets · knows sigma (`S-b0aee77b`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5·log^2.5 vs lower 0.5·log^0.5 (log_gap)
- d: upper 1.5 vs lower 0.5 (poly_gap)
- best upper: `d*sigma*sqrt(T*d*log(T/(d*lam) + 1)**3)*log(1/delta)` (O; xu2022langevin Theorem 4.2) [delta=1/T]
- best lower: `sqrt(T*d*log(n_act)*log(T/d))` (Omega; inherited from li2019nearlyminimax Theorem 2); `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 10); `d*sqrt(T*eps_c*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 21)
- relies on inherited bounds: True

## stochastic · continuum_other · partial_monitoring feedback · {unimodal} · general_model_class · posted price (`S-75b70650`, 1 papers): regret, worst_case — **poly gap**
- K: upper 0.5 vs lower 0 (poly_gap)
- T: upper 0.5 vs lower -0.333333 (poly_gap)
- best upper: `V_val*(V_val + 1) + sqrt(K*T)` (O_tilde; inherited from cesabianchi2018dynamic Theorem 3)
- best lower: `T**(2/3 - eps_alg)` (Omega; xu2022towards Theorem 7)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · bernoulli · finite (`S-e9a6ccf2`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- d: upper 1 vs lower 1 (tight)
- best upper: `Delta_max*m_arms*(1 + pi**2/3) + sum_arms(12*L_size**2*a_max**2*log(T)/Delta_i_min)` (exact; inherited from chen2013combinatorial Section 4.3); `Delta_max*(pi**2*L*d/3 + d + 4*L**2*a_max**2*d*(L + 1)*log(T)/Delta_min**2)` (exact; inherited from gai2010combinatorial Theorem (c1:upperbound))
- best lower: `m*(d - m)*log(T)/(4*Delta)` (liminf; inherited from kveton2014tight Proposition 1); `(d - m)*log(T)/(4*Delta)` (liminf; inherited from kveton2014matroid Theorem 4)
- relies on inherited bounds: True

## corrupted stochastic · linear (finite actions) · adversarial contexts · conditionally_subgaussian · time_varying_action_sets · knows C, sigma · finite (`S-686632ef`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5·log^1 vs lower 0.5·log^0.5 (log_gap)
- d: upper 1.5 vs lower 0.5 (poly_gap)
- best upper: `C*d*sqrt(d*log(T)*log(T/delta)) + d*sqrt(T*d*log(T)*log(T/delta))` (O; xu2026corruption Section 4 (discussion after Theorem 4.1)) [delta=1/T]
- best lower: `sqrt(T*d*log(n_act)*log(T/d))` (Omega; inherited from li2019nearlyminimax Theorem 2); `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 10); `d*sqrt(T*eps_c*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 21)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · adversarial contexts · bernoulli · time_varying_action_sets · knows beta_holder · finite (`S-75294cd3`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.923·log^1 vs lower 0.5 (poly_gap)
- d: upper 0.308 vs lower 0 (poly_gap)
- best upper: `T**((D_ctx + 2*beta_holder)/(D_ctx + 3*beta_holder))*log(T)` (O; yang2019edge Theorem 1)
- best lower: `sqrt(T)` (Omega; inherited from xu2025online Theorem 5)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · bernoulli · knows m · finite (`S-de562ab6`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5 vs lower 0 (poly_gap)
- best upper: `sqrt(T*d*m)` (O; inherited from chen2025note Theorem 1); `sqrt(T*d*m)` (O; inherited from chen2026further Theorem 3); `sqrt(T*d*m)/gamma_alg` (O; inherited from zimmert2019beating Theorem 1)
- best lower: `sqrt(T)` (Omega; inherited from xu2025online Theorem 5)
- relies on inherited bounds: True

## stochastic · K-armed · rewards in [0,1] · delayed_feedback (`S-edb62e6e`, 1 papers): regret, instance_dependent — **poly gap**
- K: upper 0.5 vs lower 1 (poly_gap)
- T: upper 0.5·log^0.5 vs lower 0·log^1 (poly_gap)
- best upper: `Ed_max*log(T) + sqrt(T*n_dim*log(K*T))` (O; inherited from schlisselberg2026near Theorem E.7); `sigma_max*log(sigma_max) + sqrt(K*T*log(K*T))` (O; inherited from schlisselberg2026near Theorem (thm:loss-independent-adv-delay)); `Ed_max*sqrt(K)*log(T) + K**(3/2)*log(T)**2*log(log(K)) + sqrt(K*T*log(K*T))` (O; inherited from schlisselberg2026near Theorem (thm:lossDependGeneral))
- best lower: `sum_subopt(Delta_i/kl(mu_i/R_max, mu_star/R_max))*log(T)` (liminf; inherited from romano2022multi Theorem 1)
- relies on inherited bounds: True

## adversarial (adaptive) · combinatorial · semi_bandit feedback · rewards in [0,1] · knows m · finite (`S-84b672d8`, 1 papers): expected_regret, worst_case — **poly gap**
- T: upper 0.5·log^1 vs lower 0.5 (log_gap)
- d: upper 0.5 vs lower 0 (poly_gap)
- best upper: `1.2*sqrt(T)*m*log(5/delta) + sqrt(T)*(2*sqrt(2)*sqrt(log(5/delta)) + 1.2) + 3*m*sqrt(T*d*(log(d/m) + 1)) + 2*sqrt(d*log(5/delta))*(sqrt(m) + m*sqrt(log(d/m) + 1)) + sqrt(T*d*m)*(log(5*d/delta) + 2) + sqrt(2)*sqrt(T*m*log(5/delta))*(sqrt(log(d/m) + 1) + 1)` (exact; inherited from neu2015importance Theorem 2) [delta=1/T]
- best lower: `sqrt(T)` (Omega; inherited from xu2025online Theorem 5)
- relies on inherited bounds: True

## adversarial (oblivious) · combinatorial · semi_bandit feedback · rewards in [0,1] · knows m · finite (`S-62fa8bba`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5 vs lower 0 (poly_gap)
- best upper: `sqrt(T*d*m)` (O; inherited from chen2025note Theorem 1); `sqrt(T*d*m)` (O; inherited from chen2026further Theorem 3); `sqrt(T*d*m)/gamma_alg` (O; inherited from zimmert2019beating Theorem 1)
- best lower: `sqrt(T)` (Omega; inherited from xu2025online Theorem 5)
- relies on inherited bounds: True

## adversarial (adaptive) · linear · bounded_pm1 · arms_span_Rd · arbitrary compact (`S-f9aedae9`, 1 papers): hp_regret, worst_case — **poly gap**
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5·log^0.5 (poly_gap)
- best upper: `d*sqrt(T*log(T/delta))` (O; zimmert2022return Theorem 5)
- best lower: `sqrt(T*d*(log(d) + log(1/delta)))` (Omega; inherited from bacchiocchi2026efficient Corollary 1)
- relies on inherited bounds: True

## adversarial (adaptive) · linear · bounded_pm1 · arms_span_Rd · arbitrary compact (`S-f9aedae9`, 1 papers): pseudo_regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 30)
- relies on inherited bounds: True

## adversarial (adaptive) · linear · bounded_pm1 · arms_span_Rd · arbitrary compact (`S-f9aedae9`, 1 papers): expected_regret, worst_case — **poly gap**
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `d*sqrt(T*log(T/delta))` (O; zimmert2022return Theorem 5) [delta=1/T]
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## adversarial (adaptive) · linear (finite actions) · bounded_pm1 · arms_span_Rd · finite (`S-d28e0dff`, 1 papers): pseudo_regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 30)
- relies on inherited bounds: True

## adversarial (adaptive) · linear (finite actions) · bounded_pm1 · arms_span_Rd · finite (`S-d28e0dff`, 1 papers): expected_regret, worst_case — **poly gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T*d*log(K/delta))` (O; zimmert2022return Theorem 6) [delta=1/T]; `d*sqrt(T*log(T/delta))` (O; inherited from zimmert2022return Theorem 5) [delta=1/T]
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · adversarial contexts · rewards in [0,1] · knows function_class (`S-dfd8a6e3`, 1 papers): hp_regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 4*sqrt(log(3/delta)) + 1) + T**(1/3)*(2*sqrt(log(M_size)*log(3/delta)) + sqrt(log(M_size)) + 4*log(3/delta)) + 2*sqrt(log(M_size))*log(3/delta)` (exact; inherited from skalse2026online Theorem 3)
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] (`S-d6ba6adf`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## adversarial (adaptive) · linear (finite actions) · bounded_pm1 · arms_span_Rd · finite (`S-cacaa1b7`, 1 papers): pseudo_regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 30)
- relies on inherited bounds: True

## adversarial (adaptive) · linear (finite actions) · bounded_pm1 · arms_span_Rd · finite (`S-cacaa1b7`, 1 papers): expected_regret, worst_case — **poly gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T*d*log(K/delta))` (O; inherited from zimmert2022return Theorem 6) [delta=1/T]; `d*sqrt(T*log(T/delta))` (O; inherited from zimmert2022return Theorem 5) [delta=1/T]
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · adversarial contexts · rewards in [0,1] · knows function_class (`S-0945a108`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · general_model_class · knows moment_bound, reward_family (`S-723856d3`, 1 papers): regret, instance_dependent — **poly gap**
- T: upper 1 vs lower 0·log^1 (poly_gap)
- best upper: `Min(T*mu_star, D_star*mu_star + T*eps_star + sqrt(D_star*T*mu_star))` (O; inherited from carpentier2026revealing Theorem 2)
- best lower: `sum_subopt(Delta_i/KL_i)*log(T)` (liminf; inherited from lai1985asymptotically Theorem 1)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] (`S-25ba82d1`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] (`S-25ba82d1`, 1 papers): regret, instance_dependent — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `C_R*d_star*sqrt(T*log(Max(E, T/delta)))*(M_b + d_star*sqrt(B_mis*log(Max(E, 11*log(T/delta))))) + 2*M_b + 8*c_u*d_star*sqrt(B_mis*T)*log(11*M_b*log(T)/delta)` (exact; inherited from pacchiano2020regret Theorem A.6) [delta=1/T]
- best lower: `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows N_exp (`S-dc7bb219`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows N_exp (`S-dc7bb219`, 1 papers): regret, instance_dependent — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `C_R*d_star*sqrt(T*log(Max(E, T/delta)))*(M_b + d_star*sqrt(B_mis*log(Max(E, 11*log(T/delta))))) + 2*M_b + 8*c_u*d_star*sqrt(B_mis*T)*log(11*M_b*log(T)/delta)` (exact; inherited from pacchiano2020regret Theorem A.6) [delta=1/T]
- best lower: `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows N_exp, function_class (`S-12e52206`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows function_class (`S-ad54edd0`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows function_class (`S-ad54edd0`, 1 papers): regret, instance_dependent — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `C_R*d_star*sqrt(T*log(Max(E, T/delta)))*(M_b + d_star*sqrt(B_mis*log(Max(E, 11*log(T/delta))))) + 2*M_b + 8*c_u*d_star*sqrt(B_mis*T)*log(11*M_b*log(T)/delta)` (exact; inherited from pacchiano2020regret Theorem A.6) [delta=1/T]
- best lower: `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows function_class (`S-b4ca506b`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · continuum_other · partial_monitoring feedback · {bounded} · rewards in [0,1] · second price auction (value after action) (`S-6a331e1b`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `sqrt(T)*log(T)` (O; inherited from achddou2020efficient Theorem 5); `sqrt(T)*log(T)` (O; inherited from achddou2020efficient Theorem 5); `sqrt(T)*log(T)` (O; inherited from achddou2020efficient Theorem 5)
- best lower: `log(T)` (Omega; inherited from weed2015online Theorem 3)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · adversarial contexts · conditionally_subgaussian · time_varying_action_sets · knows L_feat, S, sigma · finite (`S-34bd0c6c`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5·log^1 vs lower 0.5·log^0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T*d*log(L_feat*T/(d*lam) + 1))*(S*sqrt(lam) + sigma*sqrt(d*log(L_feat*T**2/(d*lam) + T)))` (O; inherited from cella2020meta Corollary 1); `sqrt(T)*d*log(T)` (O; inherited from hanna2021solving Lemma 1)
- best lower: `sqrt(T*d*log(n_act)*log(T/d))` (Omega; inherited from li2019nearlyminimax Theorem 2); `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 10); `d*sqrt(T*eps_c*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 21)
- relies on inherited bounds: True

## stochastic · linear · adversarial contexts · bounded_pm1 · time_varying_action_sets · arbitrary compact (`S-c7fc2eaf`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5·log^0.55 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T)*d*delta + d*sqrt(T*log(T)*log(1/delta))*log(log(T/delta))` (O; inherited from li2019tight Theorem 2)
- best lower: `sqrt(T*d)` (Omega; inherited from chu2011suplinucb Theorem 2)
- relies on inherited bounds: True

## adversarial (adaptive) · K-armed · adversarial contexts · bernoulli · knows S_T (`S-5c024cf6`, 1 papers): pseudo_regret, worst_case — **poly gap**
- K: upper 0.333333·log^0.333333 vs lower 0.5 (poly_gap)
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(K*S_max*log(K))**(1/3)*sqrt(log(N_Theta))` (O; inherited from bubeck2012survey Theorem (th:theta-regret))
- best lower: `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 30); `sqrt(K*T)/20` (exact; inherited from bubeck2012survey Theorem (th:LBminimax))
- relies on inherited bounds: True

## adversarial (adaptive) · K-armed · adversarial contexts · rewards in [0,1] · knows function_class (`S-962bae9f`, 1 papers): pseudo_regret, worst_case — **poly gap**
- K: upper 0.333333·log^0.333333 vs lower 0.5 (poly_gap)
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(K*S_max*log(K))**(1/3)*sqrt(log(N_Theta))` (O; inherited from bubeck2012survey Theorem (th:theta-regret))
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 30)
- relies on inherited bounds: True

## adversarial (adaptive) · combinatorial · semi_bandit feedback · rewards in [0,1] · knows L_lip, m · finite (`S-72c2b121`, 1 papers): expected_regret, worst_case — **poly gap**
- T: upper 0.5·log^1 vs lower 0.5 (log_gap)
- d: upper 0.5 vs lower 0 (poly_gap)
- best upper: `1.2*sqrt(T)*m*log(5/delta) + sqrt(T)*(2*sqrt(2)*sqrt(log(5/delta)) + 1.2) + 3*m*sqrt(T*d*(log(d/m) + 1)) + 2*sqrt(d*log(5/delta))*(sqrt(m) + m*sqrt(log(d/m) + 1)) + sqrt(T*d*m)*(log(5*d/delta) + 2) + sqrt(2)*sqrt(T*m*log(5/delta))*(sqrt(log(d/m) + 1) + 1)` (exact; inherited from neu2015importance Theorem 2) [delta=1/T]
- best lower: `sqrt(T)` (Omega; inherited from xu2025online Theorem 5)
- relies on inherited bounds: True

## adversarial (adaptive) · linear (finite actions) · bounded_pm1 · arms_span_Rd · finite (`S-e9a0a033`, 1 papers): pseudo_regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 30)
- relies on inherited bounds: True

## adversarial (adaptive) · linear (finite actions) · bounded_pm1 · arms_span_Rd · finite (`S-e9a0a033`, 1 papers): expected_regret, worst_case — **poly gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T*d*log(K/delta))` (O; inherited from zimmert2022return Theorem 6) [delta=1/T]; `d*sqrt(T*log(T/delta))` (O; inherited from zimmert2022return Theorem 5) [delta=1/T]
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## adversarial (adaptive) · linear (finite actions) · bounded_pm1 · arms_span_Rd · finite (`S-814688f7`, 1 papers): pseudo_regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 30)
- relies on inherited bounds: True

## adversarial (adaptive) · linear (finite actions) · bounded_pm1 · arms_span_Rd · finite (`S-814688f7`, 1 papers): expected_regret, worst_case — **poly gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T*d*log(K/delta))` (O; inherited from zimmert2022return Theorem 6) [delta=1/T]; `d*sqrt(T*log(T/delta))` (O; inherited from zimmert2022return Theorem 5) [delta=1/T]
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## adversarial (adaptive) · linear · bounded_pm1 · convex body (`S-724d3c38`, 1 papers): pseudo_regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 6.1.1 (text after Proposition prop:bandit_lower_linear))
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · graph_feedback feedback · rewards in [0,1] (`S-ebf77d7a`, 1 papers): regret, worst_case — **poly gap**
- K: upper 0.5 vs lower 0 (poly_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `4*rng*sqrt(K*T) + 2*rng` (exact; inherited from hadiji2020adaptation Theorem 23); `sqrt(2)*sqrt(K*T)` (exact; inherited from lattimore2020mirror Section 8 (Finite-armed bandits), via Lemma 19); `9.2*sqrt(K*T)` (limsup; inherited from pogodin2019first Corollary 4.4)
- best lower: `sqrt(T*alpha_G)` (Omega; inherited from alon2014nonstochastic Theorem 5)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · partial_monitoring feedback · rewards in [0,1] · K=2 (`S-3c249a16`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(T)/sqrt(pi)` (liminf; inherited from kobzar2022based Corollary 5)
- relies on inherited bounds: True

## adversarial (oblivious) · combinatorial · semi_bandit feedback · rewards in [0,1] · knows m · finite (`S-0a8d0c58`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5 vs lower 0 (poly_gap)
- best upper: `sqrt(T*d*m)` (O; inherited from chen2025note Theorem 1); `sqrt(T*d*m)` (O; inherited from chen2026further Theorem 3); `sqrt(T*d*m)/gamma_alg` (O; inherited from zimmert2019beating Theorem 1)
- best lower: `sqrt(T)` (Omega; inherited from xu2025online Theorem 5)
- relies on inherited bounds: True

## adversarial · combinatorial · cross_learning feedback · stochastic contexts · rewards in [0,1] · knows context_distribution, loss_range, m · finite · other auction (value before action) (`S-d63317b4`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*m**2*log(1/eps_bid)**(1/3)/eps_bid + m**4*log(1/eps_bid)/eps_bid**3` (O; inherited from golrezaei2026learning Theorem 3.4)
- best lower: `sqrt(T)*m` (Omega; inherited from golrezaei2026learning Theorem 3.5)
- relies on inherited bounds: True

## corrupted stochastic · K-armed · rewards in [0,1] (`S-e4378ff8`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (log_gap)
- K: upper 2 vs lower 1 (poly_gap)
- T: upper 0·log^2 vs lower 0·log^1 (log_gap)
- best upper: `sum_subopt((C*K*log(K*T/delta) + log(T))*log(K*T/delta)/Delta_i)` (O; inherited from lykouris2018corruption Theorem 3) [delta=1/T]
- best lower: `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## corrupted stochastic · K-armed · rewards in [0,1] · K=2 (`S-9196292e`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (log_gap)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^2 vs lower 0·log^1 (log_gap)
- best upper: `sum_subopt((2*C*log(2*T/delta) + log(T))*log(2*T/delta)/Delta_i)` (O; inherited from lykouris2018corruption Theorem 3) [delta=1/T]
- best lower: `1/eps_gap` (liminf; inherited from kobzar2022based Theorem 6); `1/eps_gap` (liminf; inherited from kobzar2022based Theorem 11)
- relies on inherited bounds: True

## nonstationary_switching · K-armed · stochastic contexts · rewards in [0,1] (`S-621ba16e`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## nonstationary_switching · K-armed · stochastic contexts · rewards in [0,1] · knows M_ctx, N_exp (`S-ca2c184b`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · adversarial contexts · bernoulli (`S-3f13533a`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 30)
- relies on inherited bounds: True

## stochastic · K-armed · adversarial contexts · rewards in [0,1] (`S-ef4d3b68`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · adversarial contexts · rewards in [0,1] · knows function_class (`S-4c531a0f`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · adversarial contexts · rewards in [0,1] · knows function_class (`S-5dc68635`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · bernoulli · delayed_feedback (`S-a315ad5b`, 1 papers): regret, instance_dependent — **poly gap**
- K: upper 0.5 vs lower 1 (poly_gap)
- T: upper 0.5·log^0.5 vs lower 0·log^1 (poly_gap)
- best upper: `Ed_max*log(T) + sqrt(T*n_dim*log(K*T))` (O; inherited from schlisselberg2026near Theorem E.7); `sigma_max*log(sigma_max) + sqrt(K*T*log(K*T))` (O; inherited from schlisselberg2026near Theorem (thm:loss-independent-adv-delay)); `Ed_max*sqrt(K)*log(T) + K**(3/2)*log(T)**2*log(log(K)) + sqrt(K*T*log(K*T))` (O; inherited from schlisselberg2026near Theorem (thm:lossDependGeneral))
- best lower: `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from vernade2017stochastic Theorem 4)
- relies on inherited bounds: True

## stochastic · K-armed · gaussian_unknown_variance · knows reward_family · K=2 (`S-3fb4c8ef`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- best upper: `(8*log(T) + 1 + pi**2/2)*sum_arms(Delta_i) + 256*sum_subopt(sigma_i**2/Delta_i)*log(T)` (exact; inherited from auer2002ucb1 Theorem 4)
- best lower: `log(T)/Delta_min` (liminf; inherited from garivier2016etc Theorem 3); `log(T)/(2*Delta_min)` (liminf; inherited from garivier2016etc Theorem 6); `log(Delta_min**2*T/2)/(4*Delta_min)` (exact; inherited from bubeck2013bounded Theorem 6)
- relies on inherited bounds: True

## stochastic · K-armed · general_model_class · knows loss_range, reward_family (`S-993a402f`, 1 papers): regret, instance_dependent — **poly gap**
- T: upper 1 vs lower 0·log^1 (poly_gap)
- best upper: `Min(T*mu_star, D_star*mu_star + T*eps_star + sqrt(D_star*T*mu_star))` (O; inherited from carpentier2026revealing Theorem 2)
- best lower: `sum_subopt(Delta_i/KL_i)*log(T)` (liminf; inherited from lai1985asymptotically Theorem 1)
- relies on inherited bounds: True

## stochastic · K-armed · graph_feedback feedback · rewards in [0,1] (`S-c1d2245c`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 0 (poly_gap)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- best upper: `(1 + pi**2/3)*sum_arms(Delta_i) + 8*sum_subopt(log(T)/Delta_i)` (exact; inherited from auer2002ucb1 Theorem 1); `sum_subopt(c_alpha/Delta_i + (alpha_ucb2 + 1)*(4*alpha_ucb2 + 1)*log(2*Delta_i**2*E*T)/(2*Delta_i))` (exact; inherited from auer2002ucb1 Theorem 2); `Delta_max*K*(1 + pi**2/3) + sum_subopt(6*log(T)/Delta_i)` (exact; inherited from chen2014combinatorial Equation (eq:mabnew), Section 3.2)
- best lower: `log(T)` (Omega; inherited from caron2012leveraging Theorem 1)
- relies on inherited bounds: True

## stochastic · K-armed · graph_feedback feedback · rewards in [0,1] (`S-2550e162`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 0 (poly_gap)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- best upper: `(1 + pi**2/3)*sum_arms(Delta_i) + 8*sum_subopt(log(T)/Delta_i)` (exact; inherited from auer2002ucb1 Theorem 1); `sum_subopt(c_alpha/Delta_i + (alpha_ucb2 + 1)*(4*alpha_ucb2 + 1)*log(2*Delta_i**2*E*T)/(2*Delta_i))` (exact; inherited from auer2002ucb1 Theorem 2); `Delta_max*K*(1 + pi**2/3) + sum_subopt(6*log(T)/Delta_i)` (exact; inherited from chen2014combinatorial Equation (eq:mabnew), Section 3.2)
- best lower: `log(T)` (Omega; inherited from caron2012leveraging Theorem 1)
- relies on inherited bounds: True

## stochastic · K-armed · graph_feedback feedback · subgaussian (`S-b5c5571e`, 1 papers): regret, worst_case — **poly gap**
- Delta: upper 0 vs lower 0 (tight)
- K: upper 0.5 vs lower 0 (poly_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `sqrt(K*T) + sum_subopt(Delta_i)` (O; inherited from jin2021mots Theorem 1); `C_2*sqrt(K*T)` (exact; inherited from lattimore2015ocucb Theorem 2); `sqrt(T)` (O_tilde; inherited from abbasiyadkori2020regret Corollary 2.1)
- best lower: `sqrt(T)/80` (exact; inherited from qi2025graph Theorem 8)
- relies on inherited bounds: True

## stochastic · K-armed · graph_feedback feedback · subgaussian (`S-49f087c0`, 1 papers): regret, worst_case — **poly gap**
- Delta: upper 0 vs lower 0 (tight)
- K: upper 0.5 vs lower 0 (poly_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `sqrt(K*T) + sum_subopt(Delta_i)` (O; inherited from jin2021mots Theorem 1); `C_2*sqrt(K*T)` (exact; inherited from lattimore2015ocucb Theorem 2); `sqrt(T)` (O_tilde; inherited from abbasiyadkori2020regret Corollary 2.1)
- best lower: `sqrt(T)/80` (exact; inherited from qi2025graph Theorem 8)
- relies on inherited bounds: True

## stochastic · K-armed · heavy_tailed · knows eps_m, reward_family, u_mom (`S-8317b637`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 2·log^-1 vs lower 1 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- best upper: `sum_subopt(Delta_i + (u**(eps_m + 1)/Delta_i)**(1/eps_m)*(C_1*log(T*(Delta_i/u)**((eps_m + 1)/eps_m)/(C_1*K)) + C_2*K))` (exact; inherited from wei2020minimax Theorem 8)
- best lower: `(K - 1)*log(Delta**2*T/(K - 1))/(4*Delta)` (exact; inherited from lattimore2015ocucb Theorem 19); `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## stochastic · K-armed · partial_monitoring feedback · adversarial contexts · rewards in [0,1] (`S-afcc9af4`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · partial_monitoring feedback · adversarial contexts · rewards in [0,1] (`S-9fd5d878`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · partial_monitoring feedback · adversarial contexts · rewards in [0,1] · knows function_class (`S-bcb436e0`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · partial_monitoring feedback · adversarial contexts · rewards in [0,1] · knows function_class (`S-fe4975b0`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · partial_monitoring feedback · rewards in [0,1] (`S-de400ecb`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · partial_monitoring feedback · stochastic contexts · rewards in [0,1] · knows function_class (`S-f80fead2`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · partial_monitoring feedback · stochastic contexts · rewards in [0,1] · knows function_class (`S-04777523`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · rewards in [0,1] · delayed_feedback (`S-b64a6c36`, 1 papers): regret, instance_dependent — **poly gap**
- K: upper 0.5 vs lower 1 (poly_gap)
- T: upper 0.5·log^0.5 vs lower 0·log^1 (poly_gap)
- best upper: `Ed_max*log(T) + sqrt(T*n_dim*log(K*T))` (O; inherited from schlisselberg2026near Theorem E.7); `sigma_max*log(sigma_max) + sqrt(K*T*log(K*T))` (O; inherited from schlisselberg2026near Theorem (thm:loss-independent-adv-delay)); `Ed_max*sqrt(K)*log(T) + K**(3/2)*log(T)**2*log(log(K)) + sqrt(K*T*log(K*T))` (O; inherited from schlisselberg2026near Theorem (thm:lossDependGeneral))
- best lower: `sum_subopt(Delta_i/kl(mu_i/R_max, mu_star/R_max))*log(T)` (liminf; inherited from romano2022multi Theorem 1)
- relies on inherited bounds: True

## stochastic · K-armed · rewards in [0,1] · delayed_feedback (`S-af8e9b26`, 1 papers): regret, instance_dependent — **poly gap**
- K: upper 0.5 vs lower 1 (poly_gap)
- T: upper 0.5·log^0.5 vs lower 0·log^1 (poly_gap)
- best upper: `sigma_max*log(sigma_max) + sqrt(K*T*log(K*T))` (O; inherited from schlisselberg2026near Theorem (thm:loss-independent-adv-delay))
- best lower: `sum_subopt(Delta_i/kl(mu_i/R_max, mu_star/R_max))*log(T)` (liminf; inherited from romano2022multi Theorem 1)
- relies on inherited bounds: True

## stochastic · K-armed · rewards in [0,1] · delayed_feedback (`S-db18ba29`, 1 papers): regret, instance_dependent — **poly gap**
- K: upper 0.5 vs lower 1 (poly_gap)
- T: upper 0.5·log^0.5 vs lower 0·log^1 (poly_gap)
- best upper: `Ed_max*log(T) + sqrt(T*n_dim*log(K*T))` (O; inherited from schlisselberg2026near Theorem E.7); `sigma_max*log(sigma_max) + sqrt(K*T*log(K*T))` (O; inherited from schlisselberg2026near Theorem (thm:loss-independent-adv-delay)); `Ed_max*sqrt(K)*log(T) + K**(3/2)*log(T)**2*log(log(K)) + sqrt(K*T*log(K*T))` (O; inherited from schlisselberg2026near Theorem (thm:lossDependGeneral))
- best lower: `sum_subopt(Delta_i/kl(mu_i/R_max, mu_star/R_max))*log(T)` (liminf; inherited from romano2022multi Theorem 1)
- relies on inherited bounds: True

## stochastic · K-armed · rewards in [0,1] · knows loss_range · K=2 (`S-362db0d5`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- best upper: `46*sum_subopt(Max(1, log(Delta_i**2*T/2))/Delta_i)` (exact; inherited from audibert2009moss Theorem 6); `(1 + pi**2/3)*sum_arms(Delta_i) + 8*sum_subopt(log(T)/Delta_i)` (exact; inherited from auer2002ucb1 Theorem 1); `sum_subopt(c_alpha/Delta_i + (alpha_ucb2 + 1)*(4*alpha_ucb2 + 1)*log(2*Delta_i**2*E*T)/(2*Delta_i))` (exact; inherited from auer2002ucb1 Theorem 2)
- best lower: `1/eps_gap` (liminf; inherited from kobzar2022based Theorem 6); `1/eps_gap` (liminf; inherited from kobzar2022based Theorem 11)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · bernoulli (`S-db6ad3eb`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 30)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · bernoulli · knows M_ctx, context_distribution · K=2 (`S-a915e412`, 1 papers): regret, instance_dependent — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `C_R*d_star*sqrt(T*log(Max(E, T/delta)))*(M_b + d_star*sqrt(B_mis*log(Max(E, 11*log(T/delta))))) + 2*M_b + 8*c_u*d_star*sqrt(B_mis*T)*log(11*M_b*log(T)/delta)` (exact; inherited from pacchiano2020regret Theorem A.6) [delta=1/T]
- best lower: `1/eps_gap` (liminf; inherited from kobzar2022based Theorem 6); `1/eps_gap` (liminf; inherited from kobzar2022based Theorem 11)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · bernoulli · knows function_class (`S-0717833c`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 30)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · bernoulli · knows function_class (`S-0717833c`, 1 papers): regret, instance_dependent — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `C_R*d_star*sqrt(T*log(Max(E, T/delta)))*(M_b + d_star*sqrt(B_mis*log(Max(E, 11*log(T/delta))))) + 2*M_b + 8*c_u*d_star*sqrt(B_mis*T)*log(11*M_b*log(T)/delta)` (exact; inherited from pacchiano2020regret Theorem A.6) [delta=1/T]
- best lower: `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · bernoulli · knows function_class · K=2 (`S-0c1a5aaf`, 1 papers): regret, instance_dependent — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `C_R*d_star*sqrt(T*log(Max(E, T/delta)))*(M_b + d_star*sqrt(B_mis*log(Max(E, 11*log(T/delta))))) + 2*M_b + 8*c_u*d_star*sqrt(B_mis*T)*log(11*M_b*log(T)/delta)` (exact; inherited from pacchiano2020regret Theorem A.6) [delta=1/T]
- best lower: `1/eps_gap` (liminf; inherited from kobzar2022based Theorem 6); `1/eps_gap` (liminf; inherited from kobzar2022based Theorem 11)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] (`S-bc588add`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] (`S-bc588add`, 1 papers): regret, instance_dependent — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `C_R*d_star*sqrt(T*log(Max(E, T/delta)))*(M_b + d_star*sqrt(B_mis*log(Max(E, 11*log(T/delta))))) + 2*M_b + 8*c_u*d_star*sqrt(B_mis*T)*log(11*M_b*log(T)/delta)` (exact; inherited from pacchiano2020regret Theorem A.6) [delta=1/T]
- best lower: `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] (`S-539f6667`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · expert_advice · knows N_exp (`S-e4812a6d`, 1 papers): regret, worst_case — **poly gap**
- K: upper 0.5 vs lower 0 (poly_gap)
- T: upper 0.5·log^1 vs lower 0.5 (log_gap)
- best upper: `tau*sqrt(K*T*d_N)*log(K*T/delta)` (O; inherited from foster2019model Proposition 14) [delta=1/T]
- best lower: `Min(sqrt(K*T), N_exp + sqrt(T))` (Omega_tilde; inherited from erez2024real Theorem 2)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows L_lip (`S-def9ef8a`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows L_lip (`S-def9ef8a`, 1 papers): regret, instance_dependent — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `C_R*d_star*sqrt(T*log(Max(E, T/delta)))*(M_b + d_star*sqrt(B_mis*log(Max(E, 11*log(T/delta))))) + 2*M_b + 8*c_u*d_star*sqrt(B_mis*T)*log(11*M_b*log(T)/delta)` (exact; inherited from pacchiano2020regret Theorem A.6) [delta=1/T]
- best lower: `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows N_exp, context_distribution, function_class (`S-181d244f`, 1 papers): regret, instance_dependent — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `C_R*d_star*sqrt(T*log(Max(E, T/delta)))*(M_b + d_star*sqrt(B_mis*log(Max(E, 11*log(T/delta))))) + 2*M_b + 8*c_u*d_star*sqrt(B_mis*T)*log(11*M_b*log(T)/delta)` (exact; inherited from pacchiano2020regret Theorem A.6) [delta=1/T]
- best lower: `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows N_exp, function_class (`S-c883c1ac`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows beta_holder (`S-f9d58bec`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows beta_holder (`S-f9d58bec`, 1 papers): regret, instance_dependent — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `C_R*d_star*sqrt(T*log(Max(E, T/delta)))*(M_b + d_star*sqrt(B_mis*log(Max(E, 11*log(T/delta))))) + 2*M_b + 8*c_u*d_star*sqrt(B_mis*T)*log(11*M_b*log(T)/delta)` (exact; inherited from pacchiano2020regret Theorem A.6) [delta=1/T]
- best lower: `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows function_class (`S-95ed89a6`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.666667 vs lower 0.5 (poly_gap)
- best upper: `T**(2/3)*(2*sqrt(log(M_size)) + 1)` (exact; inherited from skalse2026online Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · subgaussian · expert_advice (`S-92d1d956`, 1 papers): regret, worst_case — **poly gap**
- K: upper 0.5 vs lower 0 (poly_gap)
- T: upper 0.5·log^1 vs lower 0.5 (log_gap)
- best upper: `tau*sqrt(K*T*d_N)*log(K*T/delta)` (O; inherited from foster2019model Proposition 14) [delta=1/T]
- best lower: `Min(sqrt(K*T), N_exp + sqrt(T))` (Omega_tilde; inherited from erez2024real Theorem 2)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · subgaussian · knows M_ctx, S, sigma (`S-95e575f3`, 1 papers): regret, worst_case — **poly gap**
- T: upper 1 vs lower 0.5 (poly_gap)
- best upper: `T*delta_mis + 2*T*eps_mis + 3*n_S + 2*sqrt(6)*sigma*sqrt(T*n_S*log(T))` (exact; inherited from hong2020latent Theorem 2)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · subgaussian · knows function_class, s_sparse, sigma (`S-4da69653`, 1 papers): regret, worst_case — **poly gap**
- T: upper 1 vs lower 0.5 (poly_gap)
- best upper: `T*delta_mis + 2*T*eps_mis + 3*n_S + 2*sqrt(6)*sigma*sqrt(T*n_S*log(T))` (exact; inherited from hong2020latent Theorem 2)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · subgaussian · knows function_class, sigma (`S-86bdc338`, 1 papers): regret, worst_case — **poly gap**
- T: upper 1 vs lower 0.5 (poly_gap)
- best upper: `T*delta_mis + 2*T*eps_mis + 3*n_S + 2*sqrt(6)*sigma*sqrt(T*n_S*log(T))` (exact; inherited from hong2020latent Theorem 2)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · subgaussian · knows sigma (`S-b3688a12`, 1 papers): regret, worst_case — **poly gap**
- T: upper 1 vs lower 0.5 (poly_gap)
- best upper: `T*delta_mis + 2*T*eps_mis + 3*n_S + 2*sqrt(6)*sigma*sqrt(T*n_S*log(T))` (exact; inherited from hong2020latent Theorem 2)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · bernoulli · finite (`S-3bb2768f`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5 vs lower 0 (poly_gap)
- best upper: `sqrt(T*d*m)/gamma_alg` (O; inherited from zimmert2019beating Theorem 1)
- best lower: `sqrt(T)` (Omega; inherited from xu2025online Theorem 5)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · bernoulli · finite (`S-ee932d74`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- d: upper 1 vs lower 1 (tight)
- best upper: `Delta_max*m_arms*(1 + pi**2/3) + sum_arms(12*L_size**2*a_max**2*log(T)/Delta_i_min)` (exact; inherited from chen2013combinatorial Section 4.3); `Delta_max*(pi**2*L*d/3 + d + 4*L**2*a_max**2*d*(L + 1)*log(T)/Delta_min**2)` (exact; inherited from gai2010combinatorial Theorem (c1:upperbound))
- best lower: `m*(d - m)*log(T)/(4*Delta)` (liminf; inherited from kveton2014tight Proposition 1); `(d - m)*log(T)/(4*Delta)` (liminf; inherited from kveton2014matroid Theorem 4)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · bernoulli · knows N, reward_family · finite (`S-33ee0851`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5 vs lower 0 (poly_gap)
- best upper: `sqrt(T*d*m)/gamma_alg` (O; inherited from zimmert2019beating Theorem 1)
- best lower: `sqrt(T)` (Omega; inherited from xu2025online Theorem 5)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · rewards in [0,1] · finite (`S-2b2b4dec`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- d: upper 1 vs lower 1 (tight)
- best upper: `Delta_max*m_arms*(1 + pi**2/3) + sum_arms(12*L_size**2*a_max**2*log(T)/Delta_i_min)` (exact; inherited from chen2013combinatorial Section 4.3); `Delta_max*(pi**2*L*d/3 + d + 4*L**2*a_max**2*d*(L + 1)*log(T)/Delta_min**2)` (exact; inherited from gai2010combinatorial Theorem (c1:upperbound))
- best lower: `(d - m)*log(T)/(4*Delta)` (liminf; inherited from kveton2014matroid Theorem 4)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · rewards in [0,1] · finite (`S-2b06da38`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- d: upper 1 vs lower 1 (tight)
- best upper: `Delta_max*m_arms*(1 + pi**2/3) + sum_arms(12*L_size**2*a_max**2*log(T)/Delta_i_min)` (exact; inherited from chen2013combinatorial Section 4.3); `Delta_max*(pi**2*L*d/3 + d + 4*L**2*a_max**2*d*(L + 1)*log(T)/Delta_min**2)` (exact; inherited from gai2010combinatorial Theorem (c1:upperbound))
- best lower: `(d - m)*log(T)/(4*Delta)` (liminf; inherited from kveton2014matroid Theorem 4)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · rewards in [0,1] · finite (`S-2b06da38`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5 vs lower 0 (poly_gap)
- best upper: `sqrt(T*d*m)/gamma_alg` (O; inherited from zimmert2019beating Theorem 1)
- best lower: `sqrt(T)` (Omega; inherited from xu2025online Theorem 5)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · rewards in [0,1] · knows loss_range, m · finite (`S-c99aaa47`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- d: upper 1 vs lower 1 (tight)
- best upper: `Delta_max*m_arms*(1 + pi**2/3) + sum_arms(12*L_size**2*a_max**2*log(T)/Delta_i_min)` (exact; inherited from chen2013combinatorial Section 4.3); `Delta_max*(pi**2*L*d/3 + d + 4*L**2*a_max**2*d*(L + 1)*log(T)/Delta_min**2)` (exact; inherited from gai2010combinatorial Theorem (c1:upperbound))
- best lower: `(d - m)*log(T)/(4*Delta)` (liminf; inherited from kveton2014matroid Theorem 4)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · rewards in [0,1] · knows loss_range, m · finite (`S-c99aaa47`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5 vs lower 0 (poly_gap)
- best upper: `sqrt(T*d*m)/gamma_alg` (O; inherited from zimmert2019beating Theorem 1); `sqrt(2)*q*sqrt(T*d*m/(q - 1))` (exact; inherited from audibert2012regret Theorem 4); `2*sqrt(2)*sqrt(T*d*m)` (exact; inherited from audibert2012regret Theorem 4)
- best lower: `sqrt(T)` (Omega; inherited from xu2025online Theorem 5)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · rewards in [0,1] · knows loss_range, m · finite (`S-beb6e9d1`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- d: upper 1 vs lower 1 (tight)
- best upper: `Delta_max*m_arms*(1 + pi**2/3) + sum_arms(12*L_size**2*a_max**2*log(T)/Delta_i_min)` (exact; inherited from chen2013combinatorial Section 4.3); `Delta_max*(pi**2*L*d/3 + d + 4*L**2*a_max**2*d*(L + 1)*log(T)/Delta_min**2)` (exact; inherited from gai2010combinatorial Theorem (c1:upperbound))
- best lower: `d*log(T)/(eps_gap*m)` (Omega; inherited from yang2021combinatorial Theorem 3); `d*log(T)/eps_gap` (Omega; inherited from yang2021combinatorial Theorem 3)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · rewards in [0,1] · knows m (`S-9563c03a`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5 vs lower 0 (poly_gap)
- best upper: `sqrt(T*d*m)/gamma_alg` (O; inherited from zimmert2019beating Theorem 1); `sqrt(2)*q*sqrt(T*d*m/(q - 1))` (exact; inherited from audibert2012regret Theorem 4); `2*sqrt(2)*sqrt(T*d*m)` (exact; inherited from audibert2012regret Theorem 4)
- best lower: `sqrt(T)` (Omega; inherited from xu2025online Theorem 5)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · rewards in [0,1] · knows m · finite (`S-ccaf0249`, 1 papers): regret, instance_dependent — **poly gap**
- Delta: upper 1 vs lower 1 (tight)
- K: upper 1 vs lower 0 (poly_gap)
- T: upper 0·log^1 vs lower 0·log^1 (tight)
- d: upper 1 vs lower 1 (tight)
- best upper: `Delta_max*m_arms*(1 + pi**2/3) + sum_arms(12*L_size**2*a_max**2*log(T)/Delta_i_min)` (exact; inherited from chen2013combinatorial Section 4.3); `Delta_max*(pi**2*L*d/3 + d + 4*L**2*a_max**2*d*(L + 1)*log(T)/Delta_min**2)` (exact; inherited from gai2010combinatorial Theorem (c1:upperbound))
- best lower: `m*(d - m)*log(T)/(4*Delta)` (liminf; inherited from kveton2014tight Proposition 1)
- relies on inherited bounds: True

## stochastic · continuum_other · partial_monitoring feedback · bernoulli · second price auction (value after action) (`S-ec428ac7`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5·log^1 vs lower 0·log^1 (poly_gap)
- best upper: `sqrt(T)*log(T)` (O; inherited from achddou2020efficient Theorem 5); `sqrt(T)*log(T)` (O; inherited from achddou2020efficient Theorem 5); `sqrt(T)*log(T)` (O; inherited from achddou2020efficient Theorem 5)
- best lower: `log(T)` (Omega; inherited from weed2015online Theorem 3)
- relies on inherited bounds: True

## stochastic · kernel_rkhs · conditionally_subgaussian · knows S, gamma_T, kernel, nu_matern, sigma · hypercube (`S-3667d919`, 1 papers): hp_regret, worst_case — **poly gap**
- T: upper 0.9·log^0.6 vs lower 0.7 (poly_gap)
- best upper: `S*sqrt(T*T**(d/(d + 2*nu_matern))*log(T)**(2*nu_matern/(d + 2*nu_matern))) + sqrt(T*T**(d/(d + 2*nu_matern))*(T**(d/(d + 2*nu_matern))*log(T)**(2*nu_matern/(d + 2*nu_matern)) + log(1/delta))*log(T)**(2*nu_matern/(d + 2*nu_matern)))` (O; inherited from chowdhury2017kernelized Theorem 3)
- best lower: `S**(d/(d + 2*nu_matern))*T**((d + nu_matern)/(d + 2*nu_matern))*(sigma**2*log(1/delta))**(nu_matern/(d + 2*nu_matern))` (Omega; inherited from cai2020lower Theorem 2)
- relies on inherited bounds: True

## stochastic · kernel_rkhs · conditionally_subgaussian · knows S, gamma_T, kernel, nu_matern, sigma · hypercube (`S-3667d919`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.9·log^0.6 vs lower 0.7 (poly_gap)
- best upper: `S*sqrt(T*T**(d/(d + 2*nu_matern))*log(T)**(2*nu_matern/(d + 2*nu_matern))) + sqrt(T*T**(d/(d + 2*nu_matern))*(T**(d/(d + 2*nu_matern))*log(T)**(2*nu_matern/(d + 2*nu_matern)) + log(1/delta))*log(T)**(2*nu_matern/(d + 2*nu_matern)))` (O; inherited from chowdhury2017kernelized Theorem 3) [delta=1/T]
- best lower: `S**(d/(d + 2*nu_matern))*T**((d + nu_matern)/(d + 2*nu_matern))*sigma**(2*nu_matern/(d + 2*nu_matern))` (Omega; inherited from scarlett2017lower Theorem 2)
- relies on inherited bounds: True

## stochastic · kernel_rkhs · {bounded} · Gaussian · knows S, gamma_T, kernel, nu_matern, sigma · hypercube (`S-d135bcb9`, 1 papers): hp_regret, worst_case — **poly gap**
- T: upper 0.9·log^0.6 vs lower 0.7 (poly_gap)
- best upper: `S*sqrt(T*T**(d/(d + 2*nu_matern))*log(T)**(2*nu_matern/(d + 2*nu_matern))) + sqrt(T*T**(d/(d + 2*nu_matern))*(T**(d/(d + 2*nu_matern))*log(T)**(2*nu_matern/(d + 2*nu_matern)) + log(1/delta))*log(T)**(2*nu_matern/(d + 2*nu_matern)))` (O; inherited from chowdhury2017kernelized Theorem 3)
- best lower: `S**(d/(d + 2*nu_matern))*T**((d + nu_matern)/(d + 2*nu_matern))*(sigma**2*log(1/delta))**(nu_matern/(d + 2*nu_matern))` (Omega; inherited from cai2020lower Theorem 2)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · bounded_pm1 · finite (`S-9e47bf24`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · bounded_pm1 · knows sigma · finite (`S-d817ed3e`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · linear · bernoulli · arbitrary compact (`S-f8cfc6b0`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 30)
- relies on inherited bounds: True

## stochastic · linear · bernoulli · arbitrary compact (`S-14449637`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 30)
- relies on inherited bounds: True

## stochastic · linear · rewards in [0,1] · arbitrary compact (`S-dbe428ff`, 1 papers): regret, worst_case — **poly gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 0.5 (poly_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · structured_general · adversarial contexts · subgaussian · knows function_class, sigma (`S-1bccd550`, 1 papers): regret, worst_case — **poly gap**
- T: upper 1 vs lower 0·log^1 (poly_gap)
- best upper: `T*delta_mis + 2*T*eps_mis + 3*n_S + 2*sqrt(6)*sigma*sqrt(T*n_S*log(T))` (exact; inherited from hong2020latent Theorem 2)
- best lower: `log(T)` (Omega; inherited from salomon2011regret Proposition 10)
- relies on inherited bounds: True

## stochastic · structured_general · subgaussian · knows loss_range, r_rank, sigma (`S-d2d1223c`, 1 papers): regret, worst_case — **poly gap**
- T: upper 1 vs lower 0·log^1 (poly_gap)
- best upper: `T*delta_mis + 2*T*eps_mis + 3*n_S + 2*sqrt(6)*sigma*sqrt(T*n_S*log(T))` (exact; inherited from hong2020latent Theorem 2)
- best lower: `log(T)` (Omega; inherited from salomon2011regret Proposition 10)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · rewards in [0,1] (`S-79bab957`, 23 papers): hp_regret, worst_case — **log gap**
- K: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `5.15*sqrt(K*T*log(K/delta))` (exact; inherited from bubeck2012survey Theorem (th:exp3P)); `sqrt(K*T/log(K))*log(1/delta) + 5.15*sqrt(K*T*log(K))` (exact; inherited from bubeck2012survey Theorem (th:exp3P)); `2*sqrt(2)*sqrt(K*T*log(K)) + (sqrt(2)*sqrt(K*T/log(K)) + 1)*log(2/delta)` (exact; inherited from neu2015explore Theorem 1)
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## adversarial · K-armed · rewards in [0,1] (`S-f716f820`, 9 papers): hp_regret, worst_case — **log gap**
- K: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `2*sqrt(2)*sqrt(K*T*log(K)) + (sqrt(2)*sqrt(K*T/log(K)) + 1)*log(2/delta)` (exact; neu2015explore Theorem 1); `4*sqrt(K*T*log(K)) + (2*sqrt(K*T/log(K)) + 1)*log(2/delta)` (exact; neu2015explore Theorem 1); `5.15*sqrt(K*T*log(K/delta))` (exact; inherited from bubeck2012survey Theorem (th:exp3P))
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · rewards in [0,1] · switching_cost (`S-9d381d4e`, 7 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0.333333 (unresolved)
- T: upper 0.666667 vs lower 0.666667 (log_gap)
- best upper: `Max(C_c**(1/3)*T**(2/3), sqrt(K*T))` (O_tilde; koren2017multi Theorem 7)
- best lower: `K**(1/3)*T**(2/3)` (Omega_tilde; cheng2023understanding Proposition 1); `K**(1/3)*T**(2/3)` (Omega_tilde; dekel2013bandits Theorem 1)
- relies on inherited bounds: False

## adversarial (oblivious) · K-armed · rewards in [0,1] · bayesian_prior · knows prior (`S-9f6992e6`, 5 papers): bayesian_regret, worst_case — **log gap**
- K: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `sqrt(2)*sqrt(K*T*log(K))/2` (exact; tianhui2024active Proposition 1); `sqrt(2)*sqrt(K*T*log(K))` (exact; zimmert2019connections Example 8)
- best lower: `sqrt(K*T)` (Omega; inherited from shufaro2024bits Proposition C.1)
- relies on inherited bounds: True

## stochastic · linear · adversarial contexts · conditionally_subgaussian · time_varying_action_sets · knows L_feat, S, sigma · arbitrary compact (`S-a46b298e`, 3 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^1 vs lower 0.5·log^0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `sqrt(T*d*log(L_feat*T/(d*lam) + 1))*(S*sqrt(lam) + sigma*sqrt(d*log(L_feat*T**2/(d*lam) + T)))` (O; cella2020meta Corollary 1); `sqrt(T)*d*log(T)` (O; inherited from hanna2021solving Lemma 1)
- best lower: `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 10); `d*sqrt(T*eps_c*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 21); `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Corollary 23)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · rewards in [0,1] · knows loss_range (`S-92c42c35`, 3 papers): hp_regret, worst_case — **log gap**
- K: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `5.15*sqrt(K*T*log(K/delta))` (exact; inherited from bubeck2012survey Theorem (th:exp3P)); `sqrt(K*T/log(K))*log(1/delta) + 5.15*sqrt(K*T*log(K))` (exact; inherited from bubeck2012survey Theorem (th:exp3P)); `2*sqrt(2)*sqrt(K*T*log(K)) + (sqrt(2)*sqrt(K*T/log(K)) + 1)*log(2/delta)` (exact; inherited from neu2015explore Theorem 1)
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## corrupted stochastic · K-armed · rewards in [0,1] · knows C (`S-e92a56a1`, 3 papers): regret, worst_case — **log gap**
- K: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `C_bar*K + K + sqrt(K*T*log(K))` (O; xu2024robust Theorem 4.1); `C*K + K + sqrt(K*T*log(K))` (O; xu2026corruption Theorem 3.1); `sqrt(K*T*log(K))` (O; xu2026corruption Section 3 (discussion after Theorem 3.1))
- best lower: `C*K + sqrt(K*T)` (Omega; wang2024stochastic Proposition 1); `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1)
- relies on inherited bounds: True

## corrupted stochastic · K-armed · rewards in [0,1] · knows C (`S-e92a56a1`, 3 papers): regret, instance_dependent — **log gap**
- Delta: upper 1 vs lower 1 (log_gap)
- K: upper 1 vs lower 1 (log_gap)
- T: upper 0·log^2 vs lower 0·log^1 (log_gap)
- best upper: `C + sum_subopt(log(T)*log(K*T)/Delta_i) + K*log(1/Delta_min)*log(K/Delta_min)/Delta_min` (O; inherited from hu2025near Theorem 1)
- best lower: `C*K*xi + sum_subopt(log(T)/(2*Delta_i))` (liminf; wang2024stochastic Proposition 1); `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## adversarial · linear (finite actions) · bounded_pm1 · finite (`S-6b6e9521`, 2 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5 vs lower 0.5 (tight)
- best upper: `2*sqrt(3)*sqrt(T*d*log(K))` (exact; bubeck2012minimax Theorem 4); `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · continuum_other · partial_monitoring feedback · general_model_class · posted price (`S-f3e5976f`, 2 papers): regret, worst_case — **log gap**
- K: upper 0.5 vs lower 0.5 (log_gap)
- T: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `V_val*(V_val + 1) + sqrt(K*T)` (O_tilde; cesabianchi2018dynamic Theorem 3)
- best lower: `sqrt(K*T)` (Omega; cesabianchi2018dynamic Theorem 1); `sqrt(K*T)/375` (exact; cesabianchi2018dynamic Theorem 7)
- relies on inherited bounds: False

## corrupted stochastic · K-armed · rewards in [0,1] (`S-d6a2a630`, 2 papers): regret, instance_dependent — **log gap**
- Delta: upper 1 vs lower 1 (log_gap)
- K: upper 1 vs lower 1 (log_gap)
- T: upper 0·log^2 vs lower 0·log^1 (log_gap)
- best upper: `C + sum_subopt(log(T)*log(K*T)/Delta_i) + K*log(1/Delta_min)*log(K/Delta_min)/Delta_min` (O; hu2025near Theorem 1)
- best lower: `C*K*xi + sum_subopt(log(T)/(2*Delta_i))` (liminf; inherited from wang2024stochastic Proposition 1); `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## adversarial (adaptive) · K-armed · rewards in [0,1] · K=2 (`S-daac918b`, 2 papers): pseudo_regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5·log^-1 (log_gap)
- best upper: `sqrt(K*T)` (O; lee2025revisiting Corollary 5.4); `37*sqrt(2)*sqrt(T*q)/(1 - 1/q)` (exact; inherited from audibert2009moss Theorem 4); `2*sqrt(T)*sqrt(log(2))` (exact; inherited from bubeck2012survey Theorem (th:Exp3))
- best lower: `sqrt(T)/log(T)` (Omega; inherited from pacchiano2020model Theorem 5.2)
- relies on inherited bounds: True

## stochastic · kernel_rkhs · Gaussian · knows S, gamma_T, kernel, sigma · hypercube (`S-33988b87`, 2 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^3 vs lower 0.5·log^0.5 (log_gap)
- best upper: `sqrt(T)*log(T)**(d/2 + 5/2)` (O; inherited from vakili2020information Section 4); `S*sqrt(T*log(T)**(d + 1)) + sqrt(T*(log(T)**(d + 1) + log(1/delta))*log(T)**(d + 1))` (O; inherited from chowdhury2017kernelized Theorem 3) [delta=1/T]
- best lower: `sqrt(T*sigma**2*log(S**2*T/sigma**2)**(d/2))` (Omega; scarlett2017lower Theorem 2)
- relies on inherited bounds: True

## stochastic · kernel_rkhs · Gaussian · knows S, gamma_T, kernel, sigma · hypercube (`S-33988b87`, 2 papers): hp_regret, worst_case — **log gap**
- T: upper 0.5·log^3 vs lower 0.5·log^0.5 (log_gap)
- best upper: `S*sqrt(T*log(T)**(d + 1)) + sqrt(T*(log(T)**(d + 1) + log(1/delta))*log(T)**(d + 1))` (O; inherited from chowdhury2017kernelized Theorem 3)
- best lower: `sqrt(T*sigma**2*log(1/delta)*log(S**2*T/(sigma**2*log(1/delta)))**(d/2))` (Omega; inherited from cai2020lower Theorem 2)
- relies on inherited bounds: True

## stochastic · kernel_rkhs · Gaussian · knows S, gamma_T, kernel, nu_matern, sigma · hypercube (`S-90b13adb`, 2 papers): regret, worst_case — **log gap**
- T: upper 0.7·log^2.3 vs lower 0.7 (log_gap)
- best upper: `T**(d*(1 + (d + 2*nu_matern)/d)/(2*(d + 2*nu_matern)))*log(T)**(-d/(2*(d + 2*nu_matern)) + 5/2)` (O; inherited from vakili2020information Section 4)
- best lower: `S**(d/(d + 2*nu_matern))*T**((d + nu_matern)/(d + 2*nu_matern))*sigma**(2*nu_matern/(d + 2*nu_matern))` (Omega; scarlett2017lower Theorem 2)
- relies on inherited bounds: True

## adversarial_bounded_memory · K-armed · rewards in [0,1] (`S-1a96c540`, 2 papers): hp_regret, worst_case — **log gap**
- K: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `5.15*sqrt(K*T*log(K/delta))` (exact; inherited from bubeck2012survey Theorem (th:exp3P)); `sqrt(K*T/log(K))*log(1/delta) + 5.15*sqrt(K*T*log(K))` (exact; inherited from bubeck2012survey Theorem (th:exp3P)); `ell_inf*sqrt((K**2 + K*T)/log(K))*log(1/delta) + ell_inf*sqrt(K*T*log(K))` (O; inherited from chen2024scale Theorem 4)
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## corrupted stochastic · K-armed · rewards in [0,1] (`S-a6157481`, 2 papers): regret, instance_dependent — **log gap**
- Delta: upper 1 vs lower 1 (log_gap)
- K: upper 1 vs lower 1 (log_gap)
- T: upper 0·log^2 vs lower 0·log^1 (log_gap)
- best upper: `C + sum_subopt(log(T)*log(K*T)/Delta_i) + K*log(1/Delta_min)*log(K/Delta_min)/Delta_min` (O; inherited from hu2025near Theorem 1)
- best lower: `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85)); `C*K*xi + sum_subopt(log(T)/(2*Delta_i))` (liminf; inherited from wang2024stochastic Proposition 1)
- relies on inherited bounds: True

## stochastic · linear · conditionally_subgaussian · knows L_feat_sq, S, sigma (`S-543d4078`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^1 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `4*sqrt(T*d*log(L_feat**2*T/d + lam))*(S*sqrt(lam) + sigma*sqrt(d*log(L_feat**2*T/(d*lam) + 1) + 2*log(1/delta)))` (exact; abbasi2011oful Theorem 13) [delta=1/T]; `4*sqrt(d*log(T/d)) + 4*sqrt(2)*sqrt(T*d*log(L_feat**2*T/d + lam))*(S*sqrt(lam) + sigma*sqrt(d*log(L_feat**2*T/(d*lam) + 1) + 2*log(1/delta)))` (exact; abbasi2011oful Theorem 14) [delta=1/T]
- best lower: `sqrt(T)*d/10` (exact; inherited from dani2008stochastic Theorem 3); `sqrt(T)*(d - 1)` (Omega; inherited from shamir2015complexity Theorem 3); `sqrt(T)*(d - 1)` (Omega; inherited from shamir2015complexity Theorem 6)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · subgaussian · knows s_sparse · finite · s_sparse=1 (`S-58325da1`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 0 vs lower 0.5 (unresolved)
- best upper: `Min(K*sqrt(T)/d, sqrt(T)*d + T*sqrt(d)*eps_star)` (O_tilde; inherited from pacchiano2020model Theorem 6.1); `32*K**2*log(2*T**2*d/delta)/(1 - p_c)**2 + 4*sqrt(T)/(K - 1) + 4*delta + 8*sqrt(K*T)*(1 + sigma*sqrt(log(T/delta))/p_c) + 2*sqrt(2)*sqrt(T*log(2/delta))` (exact; inherited from kim2025linear Theorem 5) [delta=1/T]; `2*sqrt(2)*sqrt(T*d*log(T)*Max(128*d*log(T)*log(T**2/delta), 64*log(T**2/delta)**2/9))` (exact; inherited from dani2008stochastic Theorem 2) [delta=1/T]
- best lower: `sqrt(T*d)` (Omega; abbasiyadkori2012online Section 4.3 (text))
- relies on inherited bounds: True

## stochastic · K-armed · subgaussian (`S-23a6a834`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `sqrt(T)` (O_tilde; abbasiyadkori2020regret Corollary 2.1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · linear · conditionally_subgaussian · knows S, sigma · arbitrary compact (`S-d41f9966`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^1.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `2*sqrt(2)*sqrt(T*d*log(T)*Max(128*d*log(T)*log(T**2/delta), 64*log(T**2/delta)**2/9))` (exact; inherited from dani2008stochastic Theorem 2) [delta=1/T]
- best lower: `sqrt(T)*d/10` (exact; inherited from dani2008stochastic Theorem 3); `sqrt(T)*(d - 1)` (Omega; inherited from shamir2015complexity Theorem 3); `sqrt(T)*(d - 1)` (Omega; inherited from shamir2015complexity Theorem 6)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · bernoulli · knows N_exp, context_distribution, function_class (`S-448da28f`, 1 papers): regret, worst_case — **log gap**
- K: upper 0.5 vs lower 0.5 (log_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `sqrt(K*T*log(N_exp/delta))` (O_tilde; inherited from levy2026optimal Theorem 3.1) [delta=1/T]
- best lower: `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 30)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · adversarial contexts · conditionally_subgaussian · time_varying_action_sets · knows sigma · finite (`S-22c2caf0`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^0.75 vs lower 0.5·log^0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `130*(K*log(2*K*T + 1))**(1/4)*sqrt(T*d*log(T/d + 1))` (exact; inherited from jin2026nearly Corollary 17)
- best lower: `sqrt(T*d*log(n_act)*log(T/d))` (Omega; inherited from li2019nearlyminimax Theorem 2); `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 10); `d*sqrt(T*eps_c*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 21)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · graph_feedback feedback · rewards in [0,1] (`S-f6b5d7be`, 1 papers): regret, worst_case — **log gap**
- K: upper 0·log^0.5 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `K + 4*sqrt(T*alpha_tilde*log(K))` (exact; inherited from rouyer2022near Theorem 2); `2*sqrt(2)*sqrt(T)*sqrt(U1S)` (exact; inherited from he2022improved Theorem 12); `4*sqrt(6)*sqrt(T)*sqrt(U1S) + 2*sqrt(10)*sqrt(T)*sqrt(log(U1Sbar)) + sqrt(T)` (exact; inherited from he2022improved Theorem 12)
- best lower: `sqrt(T*alpha_G)` (Omega; inherited from alon2014nonstochastic Theorem 5)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · graph_feedback feedback · rewards in [0,1] · knows alpha_G (`S-36263b4c`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `K**2 + sqrt(T*alpha_G)` (O_tilde; inherited from lee2020closer Theorem 2); `2*sqrt(2)*sqrt(T)*sqrt(U1S)` (exact; inherited from he2022improved Theorem 12); `4*sqrt(6)*sqrt(T)*sqrt(U1S) + 2*sqrt(10)*sqrt(T)*sqrt(log(U1Sbar)) + sqrt(T)` (exact; inherited from he2022improved Theorem 12)
- best lower: `sqrt(T*alpha_G)` (Omega; alon2014nonstochastic Theorem 5)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · graph_feedback feedback · rewards in [0,1] · switching_cost (`S-da0ffb7f`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.666667 vs lower 0.666667·log^-1 (log_gap)
- best upper: `Max(C_c**(1/3)*T**(2/3), sqrt(K*T))` (O_tilde; inherited from koren2017multi Theorem 7)
- best lower: `T**(2/3)/log(T)` (Omega; arora2019bandits Theorem 5.1)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · graph_feedback feedback · rewards in [0,1] · switching_cost (`S-2ec26680`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.666667 vs lower 0.666667·log^-1 (log_gap)
- best upper: `Max(C_c**(1/3)*T**(2/3), sqrt(K*T))` (O_tilde; inherited from koren2017multi Theorem 7)
- best lower: `T**(2/3)*alpha_G**(1/3)/(16*log(T))` (exact; arora2019bandits Theorem I.3); `T**(2/3)/log(T)` (Omega; inherited from arora2019bandits Theorem 5.1)
- relies on inherited bounds: True

## stochastic · K-armed · rewards in [0,1] · gap_bounded_below (`S-2b87aca9`, 1 papers): regret, instance_dependent — **log gap**
- Delta: upper 1 vs lower 1 (log_gap)
- K: upper 1 vs lower 1 (log_gap)
- T: upper 0·log^1 vs lower 0 (log_gap)
- best upper: `(1 + pi**2/3)*sum_arms(Delta_i) + 8*sum_subopt(log(T)/Delta_i)` (exact; inherited from auer2002ucb1 Theorem 1); `sum_subopt(c_alpha/Delta_i + (alpha_ucb2 + 1)*(4*alpha_ucb2 + 1)*log(2*Delta_i**2*E*T)/(2*Delta_i))` (exact; inherited from auer2002ucb1 Theorem 2); `Delta_max*K*(1 + pi**2/3) + sum_subopt(6*log(T)/Delta_i)` (exact; inherited from chen2014combinatorial Equation (eq:mabnew), Section 3.2)
- best lower: `Min(K/Delta_min, Delta_min*T)` (Omega; inherited from foster2021statistical Section 6.1.5 (text after Proposition prop:bandit_gap_tabular))
- relies on inherited bounds: True

## adversarial · combinatorial · semi_bandit feedback · rewards in [0,1] · finite (`S-cfad2886`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `sqrt(2)*sqrt(E*T*d*log(E*d))` (exact; audibert2011minimax Theorem 16)
- best lower: `0.05*sqrt(T*d)` (exact; audibert2011minimax Theorem 21)
- relies on inherited bounds: False

## stochastic · continuum_other · {bounded} · rewards in [0,1] · knapsack_constraints · knows B · posted price (`S-167101a3`, 1 papers): regret, worst_case — **log gap**
- T: upper 0·log^0.666667 vs lower 0 (log_gap)
- best upper: `(B*log(T))**(2/3)` (O; babaioff2011dynamic Theorem 1.2)
- best lower: `B**(2/3)` (Omega; babaioff2011dynamic Theorem 6.1(a))
- relies on inherited bounds: False

## stochastic · linear (finite actions) · adversarial contexts · conditionally_subgaussian · time_varying_action_sets · knows S, sigma · finite (`S-e2a2c25e`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^0.75 vs lower 0.5·log^0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `130*(K*log(2*K*T + 1))**(1/4)*sqrt(T*d*log(T/d + 1))` (exact; inherited from jin2026nearly Corollary 17)
- best lower: `sqrt(T*d*log(n_act)*log(T/d))` (Omega; inherited from li2019nearlyminimax Theorem 2); `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 10); `d*sqrt(T*eps_c*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 21)
- relies on inherited bounds: True

## stochastic · linear · adversarial contexts · conditionally_subgaussian · time_varying_action_sets · knows S, function_class, sigma · arbitrary compact (`S-6a4b406c`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^1 vs lower 0.5·log^0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `2*sqrt(2)*sqrt(T*d*log(L_feat**2*T/(d*lam) + 1))*Max(1, sqrt(S**2*lam + d*sigma**2*log(L_feat**2*T/(d*lam) + 1) + 2*sigma**2*log(1/delta)))` (exact; baumgrtner2026gray Corollary 2) [delta=1/T]
- best lower: `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 10); `d*sqrt(T*eps_c*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 21); `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Corollary 23)
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · heavy_tailed · knows m, moment_bound · finite (`S-02114d8e`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `G_max*d + Min(alpha_psi*sqrt(T*d*m), alpha_psi**2*d/mu_min + alpha_psi*sqrt(T*(d + m)))` (O_tilde; begunov2026improved Theorem 1)
- best lower: `Min(T, sqrt(T*d/m))` (Omega; inherited from begunov2026improved Theorem 13)
- relies on inherited bounds: True

## adversarial · linear · bounded_pm1 · unit ball (`S-8f8244d1`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `3*sqrt(T*d*log(T))` (exact; bubeck2012minimax Theorem 6)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 6.1.1 (text after Proposition prop:bandit_lower_linear))
- relies on inherited bounds: True

## adversarial (adaptive) · K-armed · adversarial contexts · rewards in [0,1] · knows M_ctx (`S-ad3afe31`, 1 papers): pseudo_regret, worst_case — **log gap**
- K: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `sqrt(2)*sqrt(K*M_ctx*T*log(K))` (exact; bubeck2012survey Theorem (th:context-simple))
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 30)
- relies on inherited bounds: True

## adversarial (oblivious) · linear (finite actions) · bounded_pm1 · arms_span_Rd · finite (`S-f8d98c81`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5 vs lower 0.5 (tight)
- best upper: `2*sqrt(3)*sqrt(T*d*log(N_K))` (exact; bubeck2012survey Theorem (th:exp2john)); `2*sqrt(3)*sqrt(T*d*log(K))` (exact; inherited from bubeck2012minimax Theorem 4); `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## adversarial (oblivious) · linear (finite actions) · bounded_pm1 · arms_span_Rd · finite (`S-f8d98c81`, 1 papers): hp_regret, worst_case — **log gap**
- K: upper 0·log^0.5 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `sqrt(T*d*log(K/delta))` (O; inherited from zimmert2022return Theorem 6)
- best lower: `sqrt(T*(d - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## adversarial (oblivious) · linear · bounded_pm1 · unit ball (`S-555d47bc`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `3*sqrt(T*d*log(T))` (exact; bubeck2012survey Theorem (th:ball)); `3*sqrt(T*d*log(T))` (exact; inherited from bubeck2012minimax Theorem 6)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 6.1.1 (text after Proposition prop:bandit_lower_linear))
- relies on inherited bounds: True

## stochastic · linear · Gaussian · lp ball · p_norm=> 2 (`S-ca857d51`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^1.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `2*sqrt(2)*sqrt(T*d*log(T)*Max(128*d*log(T)*log(T**2/delta), 64*log(T**2/delta)**2/9))` (exact; inherited from dani2008stochastic Theorem 2) [delta=1/T]
- best lower: `sqrt(T)*d` (Omega; bubeck2017sparsity Theorem 4)
- relies on inherited bounds: True

## stochastic · kernel_rkhs · {bounded} · Gaussian · knows S, gamma_T, kernel, sigma · hypercube (`S-3d4816ee`, 1 papers): hp_regret, worst_case — **log gap**
- T: upper 0.5·log^3 vs lower 0.5·log^0.5 (log_gap)
- best upper: `S*sqrt(T*log(T)**(d + 1)) + sqrt(T*(log(T)**(d + 1) + log(1/delta))*log(T)**(d + 1))` (O; inherited from chowdhury2017kernelized Theorem 3)
- best lower: `sqrt(T*sigma**2*log(1/delta)*log(S**2*T/(sigma**2*log(1/delta)))**(d/2))` (Omega; cai2020lower Theorem 2)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · rewards in [0,1] · delayed_feedback · knows D · N=1 (`S-0baa6640`, 1 papers): regret, worst_case — **log gap**
- K: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `D + sqrt(T*(D + K)*log(K))` (O; cesabianchi2016delay Corollary (c:delayed))
- best lower: `sqrt(T*(D + K))` (Omega; cesabianchi2016delay Corollary (c:delayed))
- relies on inherited bounds: False

## adversarial (oblivious) · K-armed · rewards in [0,1] · delayed_feedback · knows D (`S-b4ae6c82`, 1 papers): regret, worst_case — **log gap**
- K: upper 0.5 vs lower 0.5 (log_gap)
- T: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `28*sqrt(K*T*(D + 1))` (exact; cesabianchi2018nonstochastic Corollary 7); `2*sqrt(2)*sqrt(K*T*(D + 1))` (exact; cesabianchi2018nonstochastic Corollary 7)
- best lower: `sqrt(K*T*(D + 1))` (Omega_tilde; cesabianchi2018nonstochastic Theorem 10)
- relies on inherited bounds: False

## stochastic · continuum_other · full_information feedback · {bounded} · rewards in [0,1] · bilateral trade (`S-f80620ed`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `90*sqrt(T*log(T))` (exact; cesabianchi2021regret Theorem 3.1)
- best lower: `sqrt(T)/160` (exact; inherited from cesabianchi2021regret Theorem 3.2)
- relies on inherited bounds: True

## stochastic · continuum_other · full_information feedback · {bounded,lipschitz,local_smoothness_at_optimum} · rewards in [0,1] · bilateral trade (`S-2d516ee5`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `90*sqrt(T*log(T))` (exact; inherited from cesabianchi2021regret Theorem 3.1)
- best lower: `sqrt(T)/160` (exact; cesabianchi2021regret Theorem 3.2)
- relies on inherited bounds: True

## stochastic · continuum_other · partial_monitoring feedback · {bounded,lipschitz,local_smoothness_at_optimum} · rewards in [0,1] · bilateral trade (`S-36755f4a`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.666667 vs lower 0.666667 (log_gap)
- best upper: `T**(2/3)` (O_tilde; inherited from jin2026tight Theorem 1)
- best lower: `11*T**(2/3)/672` (exact; cesabianchi2021regret Theorem 4.2)
- relies on inherited bounds: True

## adversarial (oblivious) · continuum_other · partial_monitoring feedback · {bounded} · rewards in [0,1] (`S-0e101ebf`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.666667·log^0.333333 vs lower 0.666667 (log_gap)
- best upper: `T**(2/3)*log(T)**(1/3)` (O; cesabianchi2023adaptive Theorem 2); `H_br**(1/3)*T**(2/3)*log(T)**(1/3)` (O; cesabianchi2023adaptive Theorem 5)
- best lower: `C_lb*T**(2/3)` (Omega; cesabianchi2023adaptive Theorem 1)
- relies on inherited bounds: False

## adversarial_smoothed · continuum_other · partial_monitoring feedback · {bounded} · rewards in [0,1] · bilateral trade (`S-517dcde4`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.75·log^0.333333 vs lower 0.75 (log_gap)
- best upper: `T**(3/4)*(3*log(T)**(1/3) + 2/sigma_s)` (exact; cesabianchi2023repeated Theorem 4)
- best lower: `T**(3/4)/125000` (exact; cesabianchi2023repeated Theorem 3)
- relies on inherited bounds: False

## stochastic · linear (finite actions) · adversarial contexts · rewards in [0,1] · time_varying_action_sets · finite (`S-685983b4`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `sqrt(log(K/delta)) + (sqrt(T*d*log(T*d/delta)) + log(T*d/delta))/lambda_0` (O; inherited from bogunovic2020stochastic Theorem 5) [delta=1/T]
- best lower: `sqrt(T*d)` (Omega; chu2011suplinucb Theorem 2)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · rewards in [0,1] · switching_cost · m_delay=2 (`S-c8d99044`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0.333333 (unresolved)
- T: upper 0.666667 vs lower 0.666667 (log_gap)
- best upper: `Max(C_c**(1/3)*T**(2/3), sqrt(K*T))` (O_tilde; inherited from koren2017multi Theorem 7)
- best lower: `K**(1/3)*T**(2/3)` (Omega_tilde; coa2025learning Theorem 4.6)
- relies on inherited bounds: True

## adversarial (oblivious) · combinatorial · rewards in [0,1] · knows loss_range, m · finite (`S-9e530759`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 0·log^0.5 vs lower 0.5 (unresolved)
- best upper: `K_ret**(3/2)*beta_c*sqrt(T*log(d)*log(K_ret*T*d))` (O; inherited from lugosi2017hardness Theorem 3); `2*sqrt(T*m**3*(d + sqrt(m)/lambda_low)*log(1/mu_min)) + m**(5/2)*log(1/mu_min)/lambda_low` (exact; inherited from combes2015combinatorial Theorem 6); `2*sqrt(2)*sqrt(T*m**3*(d + sqrt(m)/lambda_low)*log(1/mu_min)) + 2*m**(5/2)*log(1/mu_min)/lambda_low` (exact; inherited from combes2015combinatorial Proposition 1)
- best lower: `m**(3/2)*sqrt(T*d)` (Omega_tilde; cohen2017tight Theorem 1)
- relies on inherited bounds: True

## adversarial (oblivious) · combinatorial · rewards in [0,1] · knows loss_range, m · finite (`S-5a5e7dcd`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 0·log^0.5 vs lower 0.5 (unresolved)
- best upper: `K_ret**(3/2)*beta_c*sqrt(T*log(d)*log(K_ret*T*d))` (O; inherited from lugosi2017hardness Theorem 3); `2*sqrt(T*m**3*(d + sqrt(m)/lambda_low)*log(1/mu_min)) + m**(5/2)*log(1/mu_min)/lambda_low` (exact; inherited from combes2015combinatorial Theorem 6); `2*sqrt(2)*sqrt(T*m**3*(d + sqrt(m)/lambda_low)*log(1/mu_min)) + 2*m**(5/2)*log(1/mu_min)/lambda_low` (exact; inherited from combes2015combinatorial Proposition 1)
- best lower: `m**(3/2)*sqrt(T*d)` (Omega_tilde; cohen2017tight Theorem 2)
- relies on inherited bounds: True

## adversarial (oblivious) · combinatorial · rewards in [0,1] · knows loss_range, m · finite (`S-5f2b709e`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 0·log^0.5 vs lower 0.5 (unresolved)
- best upper: `K_ret**(3/2)*beta_c*sqrt(T*log(d)*log(K_ret*T*d))` (O; inherited from lugosi2017hardness Theorem 3); `2*sqrt(T*m**3*(d + sqrt(m)/lambda_low)*log(1/mu_min)) + m**(5/2)*log(1/mu_min)/lambda_low` (exact; inherited from combes2015combinatorial Theorem 6); `2*sqrt(2)*sqrt(T*m**3*(d + sqrt(m)/lambda_low)*log(1/mu_min)) + 2*m**(5/2)*log(1/mu_min)/lambda_low` (exact; inherited from combes2015combinatorial Proposition 1)
- best lower: `m**(3/2)*sqrt(T*d)` (Omega_tilde; cohen2017tight Theorem 3)
- relies on inherited bounds: True

## adversarial (oblivious) · combinatorial · rewards in [0,1] · knows m · finite (`S-f605a7f8`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `2*sqrt(T*m**3*(d + sqrt(m)/lambda_low)*log(1/mu_min)) + m**(5/2)*log(1/mu_min)/lambda_low` (exact; combes2015combinatorial Theorem 6); `2*sqrt(2)*sqrt(T*m**3*(d + sqrt(m)/lambda_low)*log(1/mu_min)) + 2*m**(5/2)*log(1/mu_min)/lambda_low` (exact; combes2015combinatorial Proposition 1)
- best lower: `m**(3/2)*sqrt(T*d)` (Omega_tilde; inherited from cohen2017tight Theorem 1); `m**(3/2)*sqrt(T*d)` (Omega_tilde; inherited from cohen2017tight Theorem 2); `m**(3/2)*sqrt(T*d)` (Omega_tilde; inherited from cohen2017tight Theorem 3)
- relies on inherited bounds: True

## stochastic · linear · conditionally_subgaussian · arbitrary compact (`S-f078e6d2`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^1.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `2*sqrt(2)*sqrt(T*d*log(T)*Max(128*d*log(T)*log(T**2/delta), 64*log(T**2/delta)**2/9))` (exact; dani2008stochastic Theorem 2) [delta=1/T]
- best lower: `sqrt(T)*d/10` (exact; inherited from dani2008stochastic Theorem 3); `sqrt(T)*(d - 1)` (Omega; inherited from shamir2015complexity Theorem 3); `sqrt(T)*(d - 1)` (Omega; inherited from shamir2015complexity Theorem 6)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · adversarial contexts · rewards in [0,1] · knows function_class (`S-57beb5e9`, 1 papers): hp_regret, worst_case — **log gap**
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `R_istar*sqrt(T*i_star*log(T/delta))*(M_b + R_istar*sqrt(i_star)/R_1)` (O; inherited from pacchiano2022best Theorem (thm:arbe_main_regret))
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## adversarial · linear (finite actions) · bounded_pm1 · finite (`S-49d4614d`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5 vs lower 0.5 (tight)
- best upper: `sqrt(T*d*log(K))` (O; dann2023blackbox Corollary 12); `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## adversarial · K-armed · graph_feedback feedback · bounded_pm1 (`S-bd98b849`, 1 papers): regret, worst_case — **log gap**
- K: upper 0·log^0.333333 vs lower 0 (log_gap)
- T: upper 0.666667 vs lower 0.666667 (tight)
- best upper: `T**(2/3)*(delta_G*log(K))**(1/3)` (O; dann2023blackbox Corollary 19)
- best lower: `T**(2/3)/8` (exact; inherited from alon2015online Theorem 11)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · bounded_pm1 · finite (`S-468fc85f`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5 vs lower 0.5 (tight)
- best upper: `2*sqrt(3)*sqrt(T*d*log(K))` (exact; inherited from bubeck2012minimax Theorem 4); `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1); `sqrt(T*d*log(K))` (O; inherited from dann2023blackbox Corollary 12)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## general_identification · stochastic · K-armed · dueling feedback · bernoulli (`S-048234d8`, 1 papers): sample_complexity, worst_case — **log gap**
- K: upper 1·log^1.16667 vs lower 1·log^1 (log_gap)
- epsilon: upper 2 vs lower 2 (tight)
- best upper: `K*log(K)*log(log(K))**3/epsilon**2` (O; falahatgar2017maximum Corollary 14)
- best lower: `K*log(K/delta)/epsilon**2` (Omega; falahatgar2017maximum Theorem 16)
- relies on inherited bounds: False

## stochastic · linear · bounded_pm1 · unit ball (`S-d6a9cbee`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1); `3*sqrt(T*d*log(T))` (exact; inherited from bubeck2012survey Theorem (th:ball)); `3*sqrt(T*d*log(T))` (exact; inherited from bubeck2012minimax Theorem 6)
- best lower: `sqrt(T*d)` (Omega; foster2021statistical Section 6.1.1 (text after Proposition prop:bandit_lower_linear))
- relies on inherited bounds: True

## stochastic · K-armed · rewards in [0,1] · gap_bounded_below · knows Delta_min (`S-121abc62`, 1 papers): regret, instance_dependent — **log gap**
- Delta: upper 1 vs lower 1 (log_gap)
- K: upper 1 vs lower 1 (log_gap)
- T: upper 0·log^1 vs lower 0 (log_gap)
- best upper: `(1 + pi**2/3)*sum_arms(Delta_i) + 8*sum_subopt(log(T)/Delta_i)` (exact; inherited from auer2002ucb1 Theorem 1); `sum_subopt(c_alpha/Delta_i + (alpha_ucb2 + 1)*(4*alpha_ucb2 + 1)*log(2*Delta_i**2*E*T)/(2*Delta_i))` (exact; inherited from auer2002ucb1 Theorem 2); `Delta_max*K*(1 + pi**2/3) + sum_subopt(6*log(T)/Delta_i)` (exact; inherited from chen2014combinatorial Equation (eq:mabnew), Section 3.2)
- best lower: `Min(K/Delta_min, Delta_min*T)` (Omega; foster2021statistical Section 6.1.5 (text after Proposition prop:bandit_gap_tabular))
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · dueling feedback · knows m · borda winner (`S-94e1cbed`, 1 papers): regret, worst_case — **log gap**
- K: upper 0.333333·log^0.333333 vs lower 0.333333 (log_gap)
- T: upper 0.666667 vs lower 0.666667 (tight)
- best upper: `3.78*T**(2/3)*m_prime**(2/3)*(K*log(K))**(1/3)` (exact; gajane2024adversarial Theorem 1); `8.13*T**(2/3)*(K*log(K))**(1/3)` (exact; gajane2024adversarial Theorem 1)
- best lower: `K**(1/3)*T**(2/3)` (Omega; gajane2024adversarial Theorem 2)
- relies on inherited bounds: False

## stochastic · K-armed · Gaussian · knows mu_star, sigma · K=2 (`S-40047484`, 1 papers): regret, instance_dependent — **log gap**
- Delta: upper 1 vs lower 1 (log_gap)
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0 vs lower 0 (tight)
- best upper: `sum_subopt(3*Delta_i + 36*log(17/Delta_i)/Delta_i)` (exact; inherited from garivier2019explore Theorem (th:finiteRegret:mus:known)); `2*log(T)/Delta_min` (limsup; inherited from jin2020detc Theorem 2); `2*log(T)/Delta_min` (limsup; inherited from jin2020detc Theorem 3)
- best lower: `Min(Delta_min*T/2, 2*Delta_min*log(2)/(Delta_min**2 + 2*log(4*T)/T))` (exact; garivier2019explore Theorem (th:LB-BPR))
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · partial_monitoring feedback · bounded_pm1 (`S-a1c7df34`, 1 papers): regret, worst_case — **log gap**
- K: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `sqrt(K*T*log(K))/eps_obs` (O; gennaro2025instance Section 4 (Bandits with ill-conditioned observers))
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## adversarial (oblivious) · linear (finite actions) · bounded_pm1 · arms_span_Rd · finite (`S-955c8da1`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5 vs lower 0.5 (tight)
- best upper: `18*d*rng*log(K) + 12*rng*sqrt(T*d*log(K))` (exact; hadiji2020adaptation Theorem 15); `2*sqrt(3)*sqrt(T*d*log(K))` (exact; inherited from bubeck2012minimax Theorem 4); `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## adversarial (oblivious) · linear (finite actions) · bounded_pm1 · arms_span_Rd · finite (`S-955c8da1`, 1 papers): hp_regret, worst_case — **log gap**
- K: upper 0·log^0.5 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `sqrt(T*d*log(K/delta))` (O; inherited from zimmert2022return Theorem 6)
- best lower: `sqrt(T*(d - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## stochastic · K-armed · cross_learning feedback · adversarial contexts · rewards in [0,1] · knows M_ctx (`S-79380ee3`, 1 papers): regret, worst_case — **log gap**
- K: upper 0·log^1 vs lower 0 (log_gap)
- T: upper 0.5·log^1 vs lower 0.5 (log_gap)
- best upper: `Min(T, K + 3*sqrt(K*T*log(2*T)*log(K*M_ctx*T/delta)), 50*M_ctx*alpha_G*log(K)**2 + 120*sqrt(2)*sqrt(M_ctx*T*alpha_G*log(2*T)*log(K*M_ctx*T/delta))*log(K))` (exact; han2020optimal Theorem 4) [delta=1/T]
- best lower: `Min(T**(2/3), sqrt(K*T), sqrt(M_ctx*T*alpha_G))` (Omega; han2020optimal Theorem 6); `sqrt(T*Min(K, M_ctx, T**(1/3)))` (Omega_tilde; han2020optimal Corollary 2)
- relies on inherited bounds: False

## stochastic · K-armed · subgaussian · knows Delta_min, sigma (`S-eafb5403`, 1 papers): regret, instance_dependent — **log gap**
- Delta: upper 1 vs lower 1 (log_gap)
- K: upper 1 vs lower 1 (log_gap)
- T: upper 0·log^1 vs lower 0 (log_gap)
- best upper: `K*sigma*log(1 + T/K)` (O; hanna2021solving Corollary 3); `sum_subopt(Max(Delta_i, sigma**2*(c_alg + 1)**2*log(sigma**2*(c_alg + 1)**2/(Delta_i**2*c_alg**2))/(Delta_i*c_alg**2)) + 2*sigma**2*(c_alg + 1)**2*log(Delta_i**2*T/sigma**2)/Delta_i)` (O; inherited from bian2022maillard Theorem 2); `sum_subopt(B_boost*sigma**2*(c_alg + 1)**2*log(log(Delta_i**2*T/(2*sigma**2)) + 1)/(Delta_i*c_alg**2) + Delta_i + 2*sigma**2*(c_alg + 1)**2*log(Delta_i**2*T*(log(Delta_i**2*T/(2*sigma**2) + 1) + 1)/(2*sigma**2))/Delta_i)` (O; inherited from bian2022maillard Theorem 4)
- best lower: `Min(K/Delta_min, Delta_min*T)` (Omega; inherited from foster2021statistical Section 6.1.5 (text after Proposition prop:bandit_gap_tabular))
- relies on inherited bounds: True

## stochastic · linear · stochastic contexts · conditionally_subgaussian · time_varying_action_sets · arbitrary compact (`S-1ef94200`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `d*sqrt(T*log(T/delta))` (O; hanna2022contexts Corollary 1) [delta=1/T]
- best lower: `sqrt(T*d)/8` (exact; inherited from kim2022squeeze Theorem 5.6)
- relies on inherited bounds: True

## adversarial (adaptive) · linear · bounded_pm1 · knows vartheta · arbitrary compact (`S-238e890f`, 1 papers): pseudo_regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T)*d/10` (exact; inherited from dani2008stochastic Theorem 3)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · adversarial contexts · conditionally_subgaussian · time_varying_action_sets · finite (`S-da182019`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^0.75 vs lower 0.5·log^0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `130*(K*log(2*K*T + 1))**(1/4)*sqrt(T*d*log(T/d + 1))` (exact; jin2026nearly Corollary 17)
- best lower: `sqrt(T*d*log(n_act)*log(T/d))` (Omega; inherited from li2019nearlyminimax Theorem 2); `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 10); `d*sqrt(T*eps_c*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 21)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · adversarial contexts · bounded_pm1 · time_varying_action_sets · finite (`S-40244377`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `sqrt(log(K/delta)) + (sqrt(T*d*log(T*d/delta)) + log(T*d/delta))/lambda_0` (O; inherited from bogunovic2020stochastic Theorem 5) [delta=1/T]
- best lower: `sqrt(T*d)` (Omega; inherited from chu2011suplinucb Theorem 2)
- relies on inherited bounds: True

## adversarial (oblivious) · continuum_other · partial_monitoring feedback · {bounded} · rewards in [0,1] · bilateral trade (`S-6d88128c`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.666667 vs lower 0.666667 (log_gap)
- best upper: `T**(2/3)` (O_tilde; jin2026tight Theorem 1)
- best lower: `11*T**(2/3)/672` (exact; inherited from cesabianchi2021regret Theorem 4.2)
- relies on inherited bounds: True

## simple_regret · stochastic · K-armed · general_model_class (`S-eccda2d3`, 1 papers): simple_regret, worst_case — **log gap**
- K: upper 0.5·log^1 vs lower 0.5 (log_gap)
- T: upper -0.5 vs lower -0.5 (tight)
- best upper: `2*sqrt(sum_arms(sigma_i**2))*log(K)/sqrt(T)` (limsup; kato2023asymptotically Theorem 5.4)
- best lower: `sqrt(sum_arms(sigma_i**2))/(12*sqrt(T))` (liminf; kato2023asymptotically Corollary 3.6)
- relies on inherited bounds: False

## general_identification · stochastic · K-armed · bernoulli · knows reward_family · epsilon=0 (`S-ec1ff9c5`, 1 papers): sample_complexity, instance_dependent — **log gap**
- K: upper 1 vs lower 1 (log_gap)
- best upper: `K/C_min**2` (O_tilde; inherited from lindner2022interactively Theorem 2)
- best lower: `T_star*kl(delta, 1 - delta)` (exact; kaufmann2017monte Theorem 7)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · stochastic contexts · Gaussian · knows context_distribution, n_act, sigma · finite (`S-2dd8b26f`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `sqrt(log(K/delta)) + (sqrt(T*d*log(T*d/delta)) + log(T*d/delta))/lambda_0` (O; inherited from bogunovic2020stochastic Theorem 5) [delta=1/T]
- best lower: `sqrt(T*d)/8` (exact; kim2022squeeze Theorem 5.6)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · conditionally_subgaussian · finite (`S-aca5b344`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- d: upper 0 vs lower 0.5 (unresolved)
- best upper: `32*K**2*log(2*T**2*d/delta)/(1 - p_c)**2 + 4*sqrt(T)/(K - 1) + 4*delta + 8*sqrt(K*T)*(1 + sigma*sqrt(log(T/delta))/p_c) + 2*sqrt(2)*sqrt(T*log(2/delta))` (exact; kim2025linear Theorem 5) [delta=1/T]; `2*sqrt(2)*sqrt(T*d*log(T)*Max(128*d*log(T)*log(T**2/delta), 64*log(T**2/delta)**2/9))` (exact; inherited from dani2008stochastic Theorem 2) [delta=1/T]
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · bernoulli · knows d_eff · finite (`S-9f8827f8`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0 vs lower 0.5 (unresolved)
- best upper: `2*sqrt(3)*sqrt(T*d*log(K))` (exact; inherited from bubeck2012minimax Theorem 4); `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1); `sqrt(T*d*log(K))` (O; inherited from dann2023blackbox Corollary 12)
- best lower: `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 30)
- relies on inherited bounds: True

## adversarial (adaptive) · structured_general · bounded_pm1 · knows loss_range · unit ball (`S-c33ee151`, 1 papers): expected_regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `sqrt(T)` (O_tilde; kosoy2026computational Theorem 1)
- best lower: `sqrt(T)` (Omega; kosoy2026computational Theorem 3)
- relies on inherited bounds: False

## adversarial (adaptive) · linear · bounded_pm1 · nonconvex (`S-ccab9dec`, 1 papers): pseudo_regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T)*d/10` (exact; inherited from dani2008stochastic Theorem 3)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows N_exp, function_class (`S-b4cf3653`, 1 papers): regret, worst_case — **log gap**
- K: upper 0.5 vs lower 0.5 (log_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `sqrt(K*T*log(N_exp/delta))` (O_tilde; levy2026optimal Theorem 3.1) [delta=1/T]
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## nonstationary_drifting · K-armed · rewards in [0,1] · budgeted_exploration · knows B, V_T (`S-7aa04bb1`, 1 papers): dynamic_regret, worst_case — **log gap**
- T: upper 1 vs lower 1 (log_gap)
- best upper: `K**(1/3)*T*V_T**(1/3)/B**(1/3)` (O_tilde; li2025constrained Theorem C.1)
- best lower: `K**(1/3)*T*V_T**(1/3)/B**(1/3)` (Omega; li2025constrained Theorem 5.1)
- relies on inherited bounds: False

## stochastic · linear · subgaussian · knows r_rank (`S-53cf90cb`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `sqrt(T*r_rank)*(d_1 + d_2)**(3/2)*sqrt(log(1/delta))` (O_tilde; lu2020rank Theorem 1) [delta=1/T]
- best lower: `sqrt(T)*d*r_rank` (Omega; inherited from lu2020rank Theorem 6)
- relies on inherited bounds: True

## stochastic · linear · subgaussian · knows r_rank · unit ball · d_1=d, d_2=d (`S-485f33ec`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `2*sqrt(2)*d**(3/2)*sqrt(T*r_rank)*sqrt(log(1/delta))` (O_tilde; inherited from lu2020rank Theorem 1) [delta=1/T]; `2*sqrt(2)*sqrt(T*d*log(T)*Max(128*d*log(T)*log(T**2/delta), 64*log(T**2/delta)**2/9))` (exact; inherited from dani2008stochastic Theorem 2) [delta=1/T]
- best lower: `sqrt(T)*d*r_rank` (Omega; lu2020rank Theorem 6)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · partial_monitoring feedback · rewards in [0,1] · knows loss_range (`S-15db8e90`, 1 papers): regret, worst_case — **log gap**
- K: upper 0·log^0.5 vs lower 0.5 (unresolved)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `2*beta_c*sqrt(T*log(K)) + 4*beta_c*sqrt(T*log(K)*log(2*K**3*T*beta_c + K + 2)) + 1` (exact; lugosi2017hardness Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · partial_monitoring feedback · rewards in [0,1] · knows S_T, loss_range (`S-389f1a6d`, 1 papers): regret, worst_case — **log gap**
- K: upper 0·log^0.5 vs lower 0.5 (unresolved)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `2*beta_c*sqrt(T*log(K)) + 4*beta_c*sqrt(T*log(K)*log(2*K**3*T*beta_c + K + 2)) + 1` (exact; inherited from lugosi2017hardness Theorem 1)
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## adversarial (oblivious) · combinatorial · partial_monitoring feedback · rewards in [0,1] · knows loss_range · finite (`S-61fb4961`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- d: upper 0·log^0.5 vs lower 0.5 (unresolved)
- best upper: `K_ret**(3/2)*beta_c*sqrt(T*log(d)*log(K_ret*T*d))` (O; lugosi2017hardness Theorem 3)
- best lower: `Min(T, sqrt(T*d/m))` (Omega; inherited from begunov2026improved Theorem 13); `m**(3/2)*sqrt(T*d)` (Omega_tilde; inherited from cohen2017tight Theorem 1); `m**(3/2)*sqrt(T*d)` (Omega_tilde; inherited from cohen2017tight Theorem 2)
- relies on inherited bounds: True

## stochastic · lipschitz_metric · {bounded,lipschitz,local_smoothness_at_optimum} · rewards in [0,1] · batched · knows M_batch · hypercube (`S-80677037`, 1 papers): regret, worst_case — **log gap**
- T: upper 1·log^1 vs lower 1 (log_gap)
- best upper: `log(E*T)*Max(T**((d + 1)/(d + 2)), T**((d + 1)/((1 - 1/(d + 2)**M_batch)*(d + 2)))/M_batch**2, T**((d + 2)/(d + 3))/(W_mem*(M_batch - 1) + 1)**(1/(d*(d + 3))))` (O; lyu2026memory Theorem 3.1)
- best lower: `T**((d + 1)/((1 - 1/(d + 2)**M_batch)*(d + 2)))/M_batch**2` (Omega; lyu2026memory Lemma B.3)
- relies on inherited bounds: False

## pac_epsilon_best · stochastic · combinatorial · Gaussian · knows m · finite (`S-9a30ed3c`, 1 papers): sample_complexity, worst_case — **log gap**
- d: upper 1·log^1 vs lower 1 (log_gap)
- epsilon: upper 2 vs lower 2 (tight)
- best upper: `d*m*log(d/m)/epsilon**2 + d*log(1/delta)/epsilon**2` (O; maiti2026power Table 1)
- best lower: `d*m/epsilon**2 + d*log(1/delta)/epsilon**2` (Omega; maiti2026power Table 1); `m*(d - m + 1)/epsilon**2` (Omega; maiti2026power Theorem (appendix:thm-m-sets))
- relies on inherited bounds: False

## adversarial (oblivious) · K-armed · graph_feedback feedback · rewards in [0,1] (`S-f5c6f39d`, 1 papers): regret, worst_case — **log gap**
- K: upper 0·log^0.5 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `K + 4*sqrt(T*alpha_tilde*log(K))` (exact; inherited from rouyer2022near Theorem 2); `sqrt(T*alpha_G*log(K))` (O; inherited from gennaro2025instance Section 4 (Strongly observable feedback graphs)); `C_const*sqrt(T*alpha_bar*(log(K/alpha_bar) + 2)) + log(alpha_bar)/log(2)` (exact; inherited from eldowa2023minimax Theorem 3)
- best lower: `0.06*sqrt(T*alpha_G)` (exact; mannor2011from Theorem 4)
- relies on inherited bounds: True

## adversarial · K-armed · rewards in [0,1] · knows S_T (`S-239ed3e7`, 1 papers): hp_regret, worst_case — **log gap**
- K: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `5.15*sqrt(K*T*log(K/delta))` (exact; inherited from bubeck2012survey Theorem (th:exp3P)); `sqrt(K*T/log(K))*log(1/delta) + 5.15*sqrt(K*T*log(K))` (exact; inherited from bubeck2012survey Theorem (th:exp3P)); `2*sqrt(2)*sqrt(K*T*log(K)) + (sqrt(2)*sqrt(K*T/log(K)) + 1)*log(2/delta)` (exact; inherited from neu2015explore Theorem 1)
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## adversarial (adaptive) · combinatorial · semi_bandit feedback · rewards in [0,1] · knows m · finite (`S-1b5e8d17`, 1 papers): expected_regret, worst_case — **log gap**
- T: upper 0.5·log^1 vs lower 0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `1.2*sqrt(T)*m*log(5/delta) + sqrt(T)*(2*sqrt(2)*sqrt(log(5/delta)) + 1.2) + 3*m*sqrt(T*d*(log(d/m) + 1)) + 2*sqrt(d*log(5/delta))*(sqrt(m) + m*sqrt(log(d/m) + 1)) + sqrt(T*d*m)*(log(5*d/delta) + 2) + sqrt(2)*sqrt(T*m*log(5/delta))*(sqrt(log(d/m) + 1) + 1)` (exact; neu2015importance Theorem 2) [delta=1/T]
- best lower: `0.008*sqrt(T)*d` (exact; inherited from audibert2011minimax Theorem 20); `Min(T*m, sqrt(T*d*m))/20` (exact; inherited from kveton2014tight Proposition 2)
- relies on inherited bounds: True

## nonstationary_drifting · lipschitz_metric · {bounded,lipschitz,local_smoothness_at_optimum} · rewards in [0,1] · infinitely_many_arms · knows L_lip, V_T · d=1 (`S-e3112e47`, 1 papers): dynamic_regret, worst_case — **log gap**
- T: upper 0.75·log^2 vs lower 0.75 (log_gap)
- best upper: `(T**(3/4)*V_T**(1/4) + T**(2/3))*log(T)**2` (O; inherited from nguyen2025stationary Corollary 1)
- best lower: `T**(3/4)*V_T**(1/4) + T**(2/3)` (Omega; nguyen2025stationary Theorem 1)
- relies on inherited bounds: True

## nonstationary_drifting · lipschitz_metric · {bounded,lipschitz,local_smoothness_at_optimum} · rewards in [0,1] · infinitely_many_arms · knows L_lip · d=1 (`S-c0b0dc72`, 1 papers): dynamic_regret, worst_case — **log gap**
- T: upper 0.75·log^2 vs lower 0.75 (log_gap)
- best upper: `(T**(3/4)*V_T**(1/4) + T**(2/3))*log(T)**2` (O; nguyen2025stationary Corollary 1)
- best lower: `T**(3/4)*V_T**(1/4) + T**(2/3)` (Omega; inherited from nguyen2025stationary Theorem 1)
- relies on inherited bounds: True

## corrupted stochastic · K-armed · subgaussian · knows sigma (`S-d02ffcc1`, 1 papers): regret, worst_case — **log gap**
- Delta: upper 0 vs lower 0 (log_gap)
- K: upper 0.5 vs lower 0.5 (log_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `8*sigma*sqrt(K*T*log(T)) + 15*sum_arms(Delta_i)` (exact; niss2019what Theorem (thm:trMeanRegretG)); `8*sigma*sqrt(K*T*log(T)) + 15*sum_arms(Delta_i)` (exact; niss2019what Corollary (cor:tr)); `8*sigma*sqrt(K*T*log(T)) + 15*sum_arms(Delta_i)` (exact; niss2019what Theorem (thm:sMeanRegretG))
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · subgaussian · knows Delta_min (`S-3062cad4`, 1 papers): regret, instance_dependent — **log gap**
- Delta: upper 1 vs lower 1 (log_gap)
- K: upper 1 vs lower 1 (log_gap)
- T: upper 0·log^1 vs lower 0 (log_gap)
- best upper: `sum_subopt(2/(Delta_i*rho))*log(T)` (limsup; inherited from jin2021mots Theorem 2); `sum_subopt(2/Delta_i)*log(T)` (limsup; inherited from jin2021mots Theorem 3); `C_sigma*(sum_arms(Delta_i) + sum_subopt(log(T)/Delta_i))` (O; inherited from wang2026mints Theorem 1)
- best lower: `Min(K/Delta_min, Delta_min*T)` (Omega; inherited from foster2021statistical Section 6.1.5 (text after Proposition prop:bandit_gap_tabular))
- relies on inherited bounds: True

## adversarial · K-armed · adversarial contexts · rewards in [0,1] (`S-5c1aba29`, 1 papers): hp_regret, worst_case — **log gap**
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `R_istar*sqrt(T*i_star*log(T/delta))*(M_b + R_istar*sqrt(i_star)/R_1)` (O; pacchiano2022best Theorem (thm:arbe_main_regret))
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## adversarial · K-armed · adversarial contexts · rewards in [0,1] (`S-5c1aba29`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `R_istar*sqrt(T*i_star*log(T/delta))*(M_b + R_istar*sqrt(i_star)/R_1)` (O; pacchiano2022best Theorem (thm:arbe_main_regret)) [delta=1/T]
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · rewards in [0,1] · time_varying_action_sets · bayesian_prior · knows prior (`S-8fdfb862`, 1 papers): bayesian_regret, worst_case — **log gap**
- K: upper 0.5 vs lower 0.5 (log_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `4*sqrt(K*T*(6*log(T) + 2)) + 2*Min(K, T)` (exact; russo2014posterior Proposition (prop:finite))
- best lower: `sqrt(K*T)` (Omega; inherited from shufaro2024bits Proposition C.1)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · dueling feedback · bernoulli · borda winner (`S-8c03dca6`, 1 papers): regret, worst_case — **log gap**
- K: upper 0.333333·log^0.333333 vs lower 0.333333 (log_gap)
- T: upper 0.666667 vs lower 0.666667 (tight)
- best upper: `6*T**(2/3)*(K*log(K))**(1/3)` (exact; saha2020adversarial Theorem 2)
- best lower: `K**(1/3)*T**(2/3)` (Omega; saha2020adversarial Theorem (thm:lb))
- relies on inherited bounds: False

## adversarial_restricted · K-armed · dueling feedback · bernoulli · borda winner (`S-41d7b7f0`, 1 papers): regret, instance_dependent — **log gap**
- Delta: upper 2 vs lower 2 (log_gap)
- K: upper 1 vs lower 1 (log_gap)
- T: upper 0·log^1 vs lower 0 (log_gap)
- best upper: `64*K*log(2*K*T/delta)/Delta**2` (exact; saha2020adversarial Theorem (thm:ub_gap_whp)) [delta=1/T]
- best lower: `Min(K/Delta**2, Delta*T)` (Omega; saha2020adversarial Theorem (thm:lb_gap))
- relies on inherited bounds: False

## stochastic · linear · subgaussian · convex body (`S-b6cbf2c3`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^1.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `2*sqrt(2)*sqrt(T*d*log(T)*Max(128*d*log(T)*log(T**2/delta), 64*log(T**2/delta)**2/9))` (exact; inherited from dani2008stochastic Theorem 2) [delta=1/T]
- best lower: `sqrt(T)*(d - 1)` (Omega; shamir2015complexity Theorem 3); `sqrt(T)*(d - 1)` (Omega; inherited from shamir2015complexity Theorem 6); `sqrt(T)*d*r_rank` (Omega; inherited from lu2020rank Theorem 6)
- relies on inherited bounds: True

## stochastic · linear · subgaussian · hypercube (`S-173a7f73`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^1.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `2*sqrt(2)*sqrt(T*d*log(T)*Max(128*d*log(T)*log(T**2/delta), 64*log(T**2/delta)**2/9))` (exact; inherited from dani2008stochastic Theorem 2) [delta=1/T]
- best lower: `sqrt(T)*(d - 1)` (Omega; shamir2015complexity Theorem 6)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · rewards in [0,1] · bayesian_prior · knows prior · finite (`S-974a24a2`, 1 papers): bayesian_regret, worst_case — **log gap**
- K: upper 0·log^0.5 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5 vs lower 0.5 (tight)
- best upper: `sqrt(2)*sqrt(T*d*log(K))/2` (exact; inherited from russo2014information Proposition 5); `E_sqrt_l0*sqrt(T*d)` (O_tilde; inherited from russo2014posterior Proposition (prop:linear))
- best lower: `sqrt(T*d)` (Omega; shufaro2024bits Proposition C.2)
- relies on inherited bounds: True

## stochastic · continuum_other · {bounded} · rewards in [0,1] · knows N · posted price (`S-08d52959`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.666667·log^1 vs lower 0.666667 (log_gap)
- best upper: `T**(2/3)*n_buyers**(5/3)*log(T)` (O; singla2023bandit Theorem (thm:ggmain))
- best lower: `T**((beta_holder + 1)/(2*beta_holder + 1))` (Omega; inherited from gong2026minimax Theorem 5.6)
- relies on inherited bounds: True

## stochastic · lipschitz_metric · {lipschitz,local_smoothness_at_optimum} · rewards in [0,1] · infinitely_many_arms · knows L_lip · d=1 (`S-1eac80ae`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.666667·log^0.333333 vs lower 0.666667 (log_gap)
- best upper: `L_lip**(1/3)*T**(2/3)*(c_ALG + 1)*log(T)**(1/3)` (exact; slivkins2019introduction Theorem 57)
- best lower: `L_lip**(1/3)*T**(2/3)` (Omega; slivkins2019introduction Theorem 58)
- relies on inherited bounds: False

## stochastic · linear · heavy_tailed · knows eps_m, v_mom · arbitrary compact (`S-5f1831b3`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `T**(1/(eps_m + 1))*d**((3*eps_m + 1)/(2*eps_m + 2))` (O_tilde; tajdini2025improved Corollary 1)
- best lower: `sqrt(T)*d/10` (exact; inherited from dani2008stochastic Theorem 3); `T**(1/(eps_m + 1))*d**(2*eps_m/(eps_m + 1))` (Omega; inherited from tajdini2025improved Theorem 1); `sqrt(T)*(d - 1)` (Omega; inherited from shamir2015complexity Theorem 3)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · heavy_tailed · knows eps_m, v_mom · finite (`S-1643179a`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0·log^0.5 (log_gap)
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `T**(1/(eps_m + 1))*sqrt(d)*log(K)**(eps_m/(eps_m + 1))` (O_tilde; tajdini2025improved Corollary 1); `T**(1/(eps_m + 1))*d**((3*eps_m + 1)/(2*eps_m + 2))` (O_tilde; inherited from tajdini2025improved Corollary 1)
- best lower: `T**(1/(eps_m + 1))*d**(eps_m/(eps_m + 1))*(log(K)/log(d))**(eps_m/(eps_m + 1))` (Omega; tajdini2025improved Theorem 2); `T**(1/(eps_m + 1))*d**(eps_m/(eps_m + 1))*r_rank**(eps_m/(eps_m + 1))` (Omega; inherited from kang2024rank Theorem 5.1)
- relies on inherited bounds: True

## stochastic · linear · heavy_tailed · knows eps_m, v_mom · polytope (`S-880f8f8a`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `T**(1/(eps_m + 1))*d**((3*eps_m + 1)/(2*eps_m + 2))` (O_tilde; inherited from tajdini2025improved Corollary 1)
- best lower: `T**(1/(eps_m + 1))*d**(2*eps_m/(eps_m + 1))` (Omega; tajdini2025improved Theorem 1); `sqrt(T)*(d - 1)` (Omega; inherited from shamir2015complexity Theorem 6)
- relies on inherited bounds: True

## stochastic · linear · heavy_tailed · knows eps_m, v_mom · unit ball (`S-0711f5a8`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `T**(1/(eps_m + 1))*d**((3*eps_m + 1)/(2*eps_m + 2))` (O_tilde; inherited from tajdini2025improved Corollary 1)
- best lower: `T**(1/(eps_m + 1))*d**(2*eps_m/(eps_m + 1))` (Omega; tajdini2025improved Theorem 4); `sqrt(T)*d*r_rank` (Omega; inherited from lu2020rank Theorem 6)
- relies on inherited bounds: True

## stochastic · continuum_other · semi_bandit feedback · {bounded,lipschitz,local_smoothness_at_optimum} · rewards in [0,1] · knows L_lip · simplex (`S-8a58def1`, 1 papers): regret, worst_case — **log gap**
- K: upper 1 vs lower 1 (log_gap)
- T: upper 0.5 vs lower 0.666667 (unresolved)
- d: upper 0 vs lower 0 (log_gap)
- best upper: `K*T**(2/3)*log(T)**(1/3)` (O; tang2020bandit Theorem 4.2); `sqrt(T)*Max(1, L_z)*Max(d, sqrt(d*m_z))/sqrt(m_0)` (O_tilde; inherited from jagadeesan2022regret Theorem 4)
- best lower: `K*T**(2/3)` (Omega; tang2020bandit Theorem 6.1)
- relies on inherited bounds: True

## stochastic · kernel_rkhs · Gaussian · bayesian_prior · knows gamma_T, kernel, prior, sigma · hypercube · d=1 (`S-964c4fbf`, 1 papers): bayesian_regret, worst_case — **log gap**
- T: upper 0.5·log^1 vs lower 0.5·log^-0.5 (log_gap)
- best upper: `sqrt(T)*sigma*log(T)` (O; wang2022tight Theorem 1)
- best lower: `sigma*sqrt(T/log(T))` (Omega; wang2022tight Theorem 2)
- relies on inherited bounds: False

## simple_regret · stochastic · kernel_rkhs · Gaussian · bayesian_prior · knows gamma_T, kernel, prior, sigma · hypercube · d=1 (`S-bacf7e35`, 1 papers): simple_regret, worst_case — **log gap**
- T: upper -0.5·log^1 vs lower -0.5·log^-0.5 (log_gap)
- best upper: `sigma*log(T)/sqrt(T)` (O; wang2022tight Theorem 1)
- best lower: `sigma/sqrt(T*log(T))` (Omega; wang2022tight Theorem 2)
- relies on inherited bounds: False

## nonstationary_drifting · K-armed · full_information feedback · rewards in [0,1] (`S-9076fe31`, 1 papers): dynamic_regret, data_dependent — **log gap**
- K: upper 0·log^0.333333 vs lower 0 (log_gap)
- T: upper 0.666667 vs lower 0.666667 (log_gap)
- best upper: `sqrt(T*V_T*log(K)) + (Lambda_T*T*V_T*log(K))**(1/3)` (O_tilde; wei2017tracking Theorem 3.5)
- best lower: `V_T + (Lambda_T*T*V_T)**(1/3)` (Omega; inherited from wei2017tracking Theorem 4.3)
- relies on inherited bounds: True

## adversarial (adaptive) · linear · bounded_pm1 · arbitrary compact (`S-a0a4a7e2`, 1 papers): pseudo_regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `sqrt(T)*d` (O_tilde; wei2026follow Theorem 1)
- best lower: `sqrt(T)*d/10` (exact; inherited from dani2008stochastic Theorem 3)
- relies on inherited bounds: True

## adversarial (adaptive) · combinatorial · graph_feedback feedback · rewards in [0,1] · knows alpha_G, m · finite (`S-240b9f00`, 1 papers): expected_regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 0 vs lower 0·log^0.5 (log_gap)
- best upper: `sqrt(T)*m + sqrt(T*alpha_G*m)` (O_tilde; wen2025adversarial Theorem 1.1); `m*sqrt(T*alpha_G)` (O_tilde; inherited from wen2025adversarial Theorem 5.2); `Min(m*sqrt(T*alpha_G), sqrt(T*d*m))` (O_tilde; inherited from wen2025adversarial Theorem 5.2)
- best lower: `m*sqrt(T*log(d/m)) + sqrt(T*alpha_G*m)` (Omega; wen2025adversarial Theorem 1.3)
- relies on inherited bounds: True

## adversarial (adaptive) · combinatorial · graph_feedback feedback · rewards in [0,1] · knows alpha_G, m · finite (`S-f8a7618e`, 1 papers): expected_regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 0 vs lower 0·log^0.5 (log_gap)
- best upper: `m*sqrt(T*alpha_G)` (O_tilde; wen2025adversarial Theorem 5.2); `Min(m*sqrt(T*alpha_G), sqrt(T*d*m))` (O_tilde; wen2025adversarial Theorem 5.2)
- best lower: `m*sqrt(T*log(d/m)) + sqrt(T*alpha_G*m)` (Omega; inherited from wen2025adversarial Theorem 1.3); `0.008*sqrt(T)*d` (exact; inherited from audibert2011minimax Theorem 20)
- relies on inherited bounds: True

## adversarial (adaptive) · combinatorial · graph_feedback feedback · rewards in [0,1] · knows alpha_G, m · finite (`S-f8a7618e`, 1 papers): pseudo_regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `m*sqrt(T*alpha_G)` (O_tilde; wen2025adversarial Theorem 5.2); `Min(m*sqrt(T*alpha_G), sqrt(T*d*m))` (O_tilde; wen2025adversarial Theorem 5.2)
- best lower: `0.008*sqrt(T)*d` (exact; inherited from audibert2011minimax Theorem 20)
- relies on inherited bounds: True

## stochastic · combinatorial · full_information feedback · rewards in [0,1] · knows m · finite (`S-5283af5b`, 1 papers): regret, instance_dependent — **log gap**
- Delta: upper 1 vs lower 1 (log_gap)
- T: upper 0·log^1 vs lower 0 (log_gap)
- d: upper 0 vs lower 0 (log_gap)
- best upper: `kappa*m**2*log(2*T*d/delta)/Delta_dec` (O; inherited from wen2025optimal Theorem 7) [delta=1/T]
- best lower: `Min(m/Delta_star, Delta_star*T*m)` (Omega; wen2025optimal Theorem 2 (L2))
- relies on inherited bounds: True

## stochastic · combinatorial · graph_feedback feedback · rewards in [0,1] · knows m · finite (`S-90ebf8b3`, 1 papers): regret, instance_dependent — **log gap**
- Delta: upper 1 vs lower 1 (log_gap)
- T: upper 0·log^1 vs lower 0 (log_gap)
- d: upper 0 vs lower 0 (log_gap)
- best upper: `kappa*m**2*log(2*T*d/delta)/Delta_dec` (O; inherited from wen2025optimal Theorem 7) [delta=1/T]
- best lower: `Min(m/Delta_star, Delta_star*T*m)` (Omega; inherited from wen2025optimal Theorem 2 (L2))
- relies on inherited bounds: True

## stochastic · combinatorial · semi_bandit feedback · adversarial contexts · bounded_pm1 · time_varying_action_sets · knows m · finite · linear item features (`S-f902dbe9`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5·log^1.5 vs lower 0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `(d*m + sqrt(T*d*m))*sqrt(log(2*K*T))*log(T*m)` (O; wen2025optimal Theorem 5)
- best lower: `sqrt(T*d*m)` (Omega; wen2025optimal Theorem 6)
- relies on inherited bounds: False

## stochastic · combinatorial · graph_feedback feedback · rewards in [0,1] · knows m · finite (`S-7aa6da2e`, 1 papers): regret, instance_dependent — **log gap**
- Delta: upper 1 vs lower 1 (log_gap)
- T: upper 0·log^1 vs lower 0 (log_gap)
- d: upper 0 vs lower 0 (log_gap)
- best upper: `kappa*m**2*log(2*T*d/delta)/Delta_dec` (O; wen2025optimal Theorem 7) [delta=1/T]
- best lower: `Min(m/Delta_star, Delta_star*T*m)` (Omega; inherited from wen2025optimal Theorem 2 (L2))
- relies on inherited bounds: True

## corrupted stochastic · K-armed · rewards in [0,1] · knows m (`S-1d591128`, 1 papers): regret, instance_dependent — **log gap**
- Delta: upper 1 vs lower 1 (log_gap)
- K: upper 1 vs lower 1 (log_gap)
- T: upper 0·log^2 vs lower 0·log^1 (log_gap)
- best upper: `C + sum_subopt(log(T)*log(K*T)/Delta_i)` (O; xu2021simple Theorem 1.2); `C + sum_subopt(log(T)*log(K*T)/Delta_i) + K*log(1/Delta_min)*log(K/Delta_min)/Delta_min` (O; inherited from hu2025near Theorem 1)
- best lower: `C*K*xi + sum_subopt(log(T)/(2*Delta_i))` (liminf; inherited from wang2024stochastic Proposition 1); `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## stochastic · linear (finite actions) · adversarial contexts · heavy_tailed · time_varying_action_sets · knows eps_m, v_mom · finite (`S-8731febb`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5·log^1.5 vs lower 0.5·log^0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `sqrt(2)*T**(1/(eps_m + 1))*sqrt(d*log(2*K*T*log(T)/delta))*(120*(12*v_mom)**(1/(eps_m + 1)) + 120)*log(T) + 5*sqrt(2)*sqrt(T*log(2*K*T*log(T)/delta))` (exact; xue2020nearly Theorem 1) [delta=1/T]
- best lower: `sqrt(T*d*log(n_act)*log(T/d))` (Omega; inherited from li2019nearlyminimax Theorem 2); `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 10); `d*sqrt(T*eps_c*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 21)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · adversarial contexts · heavy_tailed · time_varying_action_sets · knows eps_m, u_mom · finite (`S-abd418f2`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5·log^2 vs lower 0.5·log^0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `2*sqrt(T) + T**(1/(eps_m + 1))*sqrt(d)*(40*u_mom + 40*sqrt(2)*sqrt(u_mom*log(2*K*T*log(T)/delta)) + 80*log(2*K*T*log(T)/delta)/3)*log(T) + 40*sqrt(T*d)*log(T)` (exact; xue2020nearly Theorem 2) [delta=1/T]
- best lower: `sqrt(T*d*log(n_act)*log(T/d))` (Omega; inherited from li2019nearlyminimax Theorem 2); `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 10); `d*sqrt(T*eps_c*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 21)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · adversarial contexts · heavy_tailed · time_varying_action_sets · bayesian_prior · knows eps_m, u_mom · finite (`S-53fc5f8a`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^2 vs lower 0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `2*sqrt(T) + T**(1/(eps_m + 1))*sqrt(d)*(40*u_mom + 40*sqrt(2)*sqrt(u_mom*log(2*K*T*log(T)/delta)) + 80*log(2*K*T*log(T)/delta)/3)*log(T) + 40*sqrt(T*d)*log(T)` (exact; inherited from xue2020nearly Theorem 2) [delta=1/T]
- best lower: `T**(1/(eps_m + 1))*(d - 1)**(eps_m/(eps_m + 1))/32` (exact; xue2020nearly Theorem 3)
- relies on inherited bounds: True

## adversarial · continuum_other · full_information feedback · adversarial contexts · rewards in [0,1] · loss_predictions · first price auction (value before action) (`S-ae446afa`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `sqrt(T)` (O_tilde; zhang2022leveraging Theorem 4)
- best lower: `sqrt(T)` (Omega_tilde; zhang2022leveraging Theorem 4)
- relies on inherited bounds: False

## nonstationary_drifting · continuum_other · full_information feedback · adversarial contexts · {bounded} · bounded_pm1 · knows V_T · first price auction (value before action) (`S-5657cac6`, 1 papers): dynamic_regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `sqrt(T*V_T)` (O_tilde; zhou2025learning Theorem (thm:full_vt_ub)); `sqrt(T*V_T)` (O_tilde; zhou2025learning Proposition (prop:restart_zhang)); `Max(1, sqrt(T*V_T))` (O_tilde; inherited from zhou2025learning Theorem (thm:full_vt_ub))
- best lower: `sqrt(T*V_T)/16` (exact; zhou2025learning Theorem (thm:full_lb))
- relies on inherited bounds: True

## nonstationary_drifting · continuum_other · full_information feedback · adversarial contexts · {bounded} · bounded_pm1 · first price auction (value before action) (`S-6ead9dfd`, 1 papers): dynamic_regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `Max(1, sqrt(T*V_T))` (O_tilde; zhou2025learning Theorem (thm:full_vt_ub)); `sqrt(T*V_T)` (O_tilde; zhou2025learning Theorem (thm:bobw))
- best lower: `sqrt(T*V_T)/16` (exact; inherited from zhou2025learning Theorem (thm:full_lb))
- relies on inherited bounds: True

## stochastic · continuum_other · bounded_pm1 · strategic_arms · other (`S-e21c7a99`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.666667·log^0.333333 vs lower 0.666667 (log_gap)
- best upper: `2*T**(2/3)*log(T)**(1/3)` (exact; zhu2022sample Theorem 6)
- best lower: `T**(2/3)` (Omega; inherited from zhu2026online Theorem 4)
- relies on inherited bounds: True

## stochastic · continuum_other · {bounded} · rewards in [0,1] · strategic_arms · other (`S-c6ddb605`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.666667·log^0.333333 vs lower 0.666667 (log_gap)
- best upper: `2*T**(2/3)*log(T)**(1/3)` (exact; inherited from zhu2022sample Theorem 6)
- best lower: `T**(2/3)` (Omega; zhu2026online Theorem 4)
- relies on inherited bounds: True

## stochastic · linear · Gaussian · bayesian_prior · knows prior, sigma (`S-50431437`, 1 papers): bayesian_regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `L_feat*d*sqrt(tr_Sigma0) + sqrt(T)*d*sigma` (O_tilde; zhu2026prior Corollary 2)
- best lower: `0.006*sqrt(T)*d` (exact; inherited from rusmevichientong2010linear Theorem 2.1)
- relies on inherited bounds: True

## adversarial (adaptive) · linear (finite actions) · bounded_pm1 · arms_span_Rd · finite (`S-d28e0dff`, 1 papers): hp_regret, worst_case — **log gap**
- K: upper 0·log^0.5 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `sqrt(T*d*log(K/delta))` (O; zimmert2022return Theorem 6)
- best lower: `sqrt(T*d*(log(d) + log(1/delta)))` (Omega; inherited from bacchiocchi2026efficient Corollary 1)
- relies on inherited bounds: True

## adversarial (adaptive) · linear (finite actions) · bounded_pm1 · arms_span_Rd · finite (`S-cacaa1b7`, 1 papers): hp_regret, worst_case — **log gap**
- K: upper 0·log^0.5 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `sqrt(T*d*log(K/delta))` (O; inherited from zimmert2022return Theorem 6)
- best lower: `sqrt(T*d*(log(d) + log(1/delta)))` (Omega; inherited from bacchiocchi2026efficient Corollary 1)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · rewards in [0,1] · knows S_T (`S-acaa5b35`, 1 papers): hp_regret, worst_case — **log gap**
- K: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `5.15*sqrt(K*T*log(K/delta))` (exact; inherited from bubeck2012survey Theorem (th:exp3P)); `sqrt(K*T/log(K))*log(1/delta) + 5.15*sqrt(K*T*log(K))` (exact; inherited from bubeck2012survey Theorem (th:exp3P)); `2*sqrt(2)*sqrt(K*T*log(K)) + (sqrt(2)*sqrt(K*T/log(K)) + 1)*log(2/delta)` (exact; inherited from neu2015explore Theorem 1)
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · adversarial contexts · conditionally_subgaussian · time_varying_action_sets · knows sigma · finite (`S-116f7c75`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^0.75 vs lower 0.5·log^0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `130*(K*log(2*K*T + 1))**(1/4)*sqrt(T*d*log(T/d + 1))` (exact; inherited from jin2026nearly Corollary 17)
- best lower: `sqrt(T*d*log(n_act)*log(T/d))` (Omega; inherited from li2019nearlyminimax Theorem 2); `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 10); `d*sqrt(T*eps_c*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 21)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · adversarial contexts · rewards in [0,1] · time_varying_action_sets · knows S, sigma · finite (`S-0e070b4c`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `sqrt(log(K/delta)) + (sqrt(T*d*log(T*d/delta)) + log(T*d/delta))/lambda_0` (O; inherited from bogunovic2020stochastic Theorem 5) [delta=1/T]
- best lower: `sqrt(T*d)` (Omega; inherited from chu2011suplinucb Theorem 2)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · conditionally_subgaussian · knows sigma · finite (`S-12cb3421`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 0 vs lower 0.5 (unresolved)
- best upper: `Min(K*sqrt(T)/d, sqrt(T)*d + T*sqrt(d)*eps_star)` (O_tilde; inherited from pacchiano2020model Theorem 6.1); `32*K**2*log(2*T**2*d/delta)/(1 - p_c)**2 + 4*sqrt(T)/(K - 1) + 4*delta + 8*sqrt(K*T)*(1 + sigma*sqrt(log(T/delta))/p_c) + 2*sqrt(2)*sqrt(T*log(2/delta))` (exact; inherited from kim2025linear Theorem 5) [delta=1/T]; `2*sqrt(2)*sqrt(T*d*log(T)*Max(128*d*log(T)*log(T**2/delta), 64*log(T**2/delta)**2/9))` (exact; inherited from dani2008stochastic Theorem 2) [delta=1/T]
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## adversarial (adaptive) · K-armed · bounded_pm1 · K=2 (`S-fb44de26`, 1 papers): pseudo_regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5·log^-1 (log_gap)
- best upper: `ell_inf*(sqrt(2)*sqrt(T) + 2)` (O; inherited from chen2024scale Theorem 1); `2*2**(1/4)*sqrt(T)` (O_tilde; inherited from wei2026follow Theorem 1); `2*sqrt(T)` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T)/log(T)` (Omega; inherited from pacchiano2020model Theorem 5.2)
- relies on inherited bounds: True

## adversarial (adaptive) · combinatorial · semi_bandit feedback · rewards in [0,1] · knows S_T, m · finite (`S-8037a108`, 1 papers): expected_regret, worst_case — **log gap**
- T: upper 0.5·log^1 vs lower 0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `1.2*sqrt(T)*m*log(5/delta) + sqrt(T)*(2*sqrt(2)*sqrt(log(5/delta)) + 1.2) + 3*m*sqrt(T*d*(log(d/m) + 1)) + 2*sqrt(d*log(5/delta))*(sqrt(m) + m*sqrt(log(d/m) + 1)) + sqrt(T*d*m)*(log(5*d/delta) + 2) + sqrt(2)*sqrt(T*m*log(5/delta))*(sqrt(log(d/m) + 1) + 1)` (exact; inherited from neu2015importance Theorem 2) [delta=1/T]
- best lower: `Min(T*m, sqrt(T*d*m))/20` (exact; inherited from kveton2014tight Proposition 2)
- relies on inherited bounds: True

## adversarial (adaptive) · combinatorial · semi_bandit feedback · rewards in [0,1] · knows m · finite (`S-5d53861f`, 1 papers): expected_regret, worst_case — **log gap**
- T: upper 0.5·log^1 vs lower 0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `1.2*sqrt(T)*m*log(5/delta) + sqrt(T)*(2*sqrt(2)*sqrt(log(5/delta)) + 1.2) + 3*m*sqrt(T*d*(log(d/m) + 1)) + 2*sqrt(d*log(5/delta))*(sqrt(m) + m*sqrt(log(d/m) + 1)) + sqrt(T*d*m)*(log(5*d/delta) + 2) + sqrt(2)*sqrt(T*m*log(5/delta))*(sqrt(log(d/m) + 1) + 1)` (exact; inherited from neu2015importance Theorem 2) [delta=1/T]
- best lower: `Min(T*m, sqrt(T*d*m))/20` (exact; inherited from kveton2014tight Proposition 2)
- relies on inherited bounds: True

## adversarial (adaptive) · linear (finite actions) · bounded_pm1 · arms_span_Rd · finite (`S-e9a0a033`, 1 papers): hp_regret, worst_case — **log gap**
- K: upper 0·log^0.5 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `sqrt(T*d*log(K/delta))` (O; inherited from zimmert2022return Theorem 6)
- best lower: `sqrt(T*d*(log(d) + log(1/delta)))` (Omega; inherited from bacchiocchi2026efficient Corollary 1)
- relies on inherited bounds: True

## adversarial (adaptive) · linear (finite actions) · bounded_pm1 · arms_span_Rd · finite (`S-814688f7`, 1 papers): hp_regret, worst_case — **log gap**
- K: upper 0·log^0.5 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `sqrt(T*d*log(K/delta))` (O; inherited from zimmert2022return Theorem 6)
- best lower: `sqrt(T*d*(log(d) + log(1/delta)))` (Omega; inherited from bacchiocchi2026efficient Corollary 1)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · adversarial contexts · rewards in [0,1] (`S-aedf65f5`, 1 papers): hp_regret, worst_case — **log gap**
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `R_istar*sqrt(T*i_star*log(T/delta))*(M_b + R_istar*sqrt(i_star)/R_1)` (O; inherited from pacchiano2022best Theorem (thm:arbe_main_regret))
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · bounded_pm1 (`S-1c3b2b88`, 1 papers): hp_regret, worst_case — **log gap**
- K: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `ell_inf*sqrt((K**2 + K*T)/log(K))*log(1/delta) + ell_inf*sqrt(K*T*log(K))` (O; inherited from chen2024scale Theorem 4); `sqrt(K*T*log(K/delta))` (O; inherited from zimmert2022return Theorem 6)
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · graph_feedback feedback · rewards in [0,1] · switching_cost (`S-2d488d6f`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.666667 vs lower 0.666667·log^-1 (log_gap)
- best upper: `Max(C_c**(1/3)*T**(2/3), sqrt(K*T))` (O_tilde; inherited from koren2017multi Theorem 7)
- best lower: `T**(2/3)/log(T)` (Omega; inherited from arora2019bandits Theorem 5.1); `T**(2/3)*alpha_G**(1/3)/(16*log(T))` (exact; inherited from arora2019bandits Theorem I.3)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · graph_feedback feedback · rewards in [0,1] · switching_cost (`S-8a20efcb`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.666667 vs lower 0.666667·log^-1 (log_gap)
- best upper: `Max(C_c**(1/3)*T**(2/3), sqrt(K*T))` (O_tilde; inherited from koren2017multi Theorem 7)
- best lower: `T**(2/3)/log(T)` (Omega; inherited from arora2019bandits Theorem 5.1)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · graph_feedback feedback · rewards in [0,1] · switching_cost (`S-14501493`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.666667 vs lower 0.666667·log^-1 (log_gap)
- best upper: `Max(C_c**(1/3)*T**(2/3), sqrt(K*T))` (O_tilde; inherited from koren2017multi Theorem 7)
- best lower: `T**(2/3)/log(T)` (Omega; inherited from arora2019bandits Theorem 5.1)
- relies on inherited bounds: True

## adversarial (oblivious) · K-armed · rewards in [0,1] · switching_cost · knows S_T (`S-ddaab066`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0.333333 (unresolved)
- T: upper 0.666667 vs lower 0.666667 (log_gap)
- best upper: `Max(C_c**(1/3)*T**(2/3), sqrt(K*T))` (O_tilde; inherited from koren2017multi Theorem 7)
- best lower: `K**(1/3)*T**(2/3)` (Omega_tilde; inherited from cheng2023understanding Proposition 1); `K**(1/3)*T**(2/3)` (Omega_tilde; inherited from dekel2013bandits Theorem 1)
- relies on inherited bounds: True

## adversarial · K-armed · adversarial contexts · rewards in [0,1] · knows L_feat, S (`S-4a7247a1`, 1 papers): hp_regret, worst_case — **log gap**
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `R_istar*sqrt(T*i_star*log(T/delta))*(M_b + R_istar*sqrt(i_star)/R_1)` (O; inherited from pacchiano2022best Theorem (thm:arbe_main_regret))
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## adversarial · K-armed · adversarial contexts · rewards in [0,1] · knows M_ctx (`S-08bbd034`, 1 papers): hp_regret, worst_case — **log gap**
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `R_istar*sqrt(T*i_star*log(T/delta))*(M_b + R_istar*sqrt(i_star)/R_1)` (O; inherited from pacchiano2022best Theorem (thm:arbe_main_regret))
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## adversarial · K-armed · rewards in [0,1] (`S-71b59325`, 1 papers): hp_regret, worst_case — **log gap**
- K: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `5.15*sqrt(K*T*log(K/delta))` (exact; inherited from bubeck2012survey Theorem (th:exp3P)); `sqrt(K*T/log(K))*log(1/delta) + 5.15*sqrt(K*T*log(K))` (exact; inherited from bubeck2012survey Theorem (th:exp3P)); `ell_inf*sqrt((K**2 + K*T)/log(K))*log(1/delta) + ell_inf*sqrt(K*T*log(K))` (O; inherited from chen2024scale Theorem 4)
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## adversarial · linear (finite actions) · bounded_pm1 · knows vartheta · finite (`S-4da500ba`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5 vs lower 0.5 (tight)
- best upper: `2*sqrt(3)*sqrt(T*d*log(K))` (exact; inherited from bubeck2012minimax Theorem 4); `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1); `sqrt(T*d*log(K))` (O; inherited from dann2023blackbox Corollary 12)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## adversarial_bounded_memory · K-armed · rewards in [0,1] · knows S_T (`S-f51983ee`, 1 papers): hp_regret, worst_case — **log gap**
- K: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- best upper: `5.15*sqrt(K*T*log(K/delta))` (exact; inherited from bubeck2012survey Theorem (th:exp3P)); `sqrt(K*T/log(K))*log(1/delta) + 5.15*sqrt(K*T*log(K))` (exact; inherited from bubeck2012survey Theorem (th:exp3P)); `ell_inf*sqrt((K**2 + K*T)/log(K))*log(1/delta) + ell_inf*sqrt(K*T*log(K))` (O; inherited from chen2024scale Theorem 4)
- best lower: `sqrt(T*(K - 1)*log(1/(4*delta)))/27` (exact; inherited from gerchinovitz2016refined Theorem 1)
- relies on inherited bounds: True

## corrupted stochastic · K-armed · bernoulli (`S-4e80ae6e`, 1 papers): regret, instance_dependent — **log gap**
- Delta: upper 1 vs lower 1 (log_gap)
- K: upper 1 vs lower 1 (log_gap)
- T: upper 0·log^2 vs lower 0·log^1 (log_gap)
- best upper: `C + sum_subopt(log(T)*log(K*T)/Delta_i) + K*log(1/Delta_min)*log(K/Delta_min)/Delta_min` (O; inherited from hu2025near Theorem 1)
- best lower: `sum_subopt(Delta_i/kl_i)*log(T)` (liminf; inherited from bubeck2012survey Theorem (th:LR85))
- relies on inherited bounds: True

## corrupted stochastic · linear · bounded_pm1 · knows vartheta · arbitrary compact (`S-9a2bb255`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T)*d/10` (exact; inherited from dani2008stochastic Theorem 3)
- relies on inherited bounds: True

## stochastic · K-armed · Gaussian · knows mu_star, reward_family, sigma · K=2 (`S-d66b7845`, 1 papers): regret, instance_dependent — **log gap**
- Delta: upper 1 vs lower 1 (log_gap)
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0 vs lower 0 (tight)
- best upper: `sum_subopt(3*Delta_i + 36*log(17/Delta_i)/Delta_i)` (exact; inherited from garivier2019explore Theorem (th:finiteRegret:mus:known)); `2*log(T)/Delta_min` (limsup; inherited from jin2020detc Theorem 2); `2*log(T)/Delta_min` (limsup; inherited from jin2020detc Theorem 3)
- best lower: `Min(Delta_min*T/2, 2*Delta_min*log(2)/(Delta_min**2 + 2*log(4*T)/T))` (exact; inherited from garivier2019explore Theorem (th:LB-BPR))
- relies on inherited bounds: True

## stochastic · K-armed · conditionally_subgaussian · knows loss_range (`S-08243091`, 1 papers): regret, worst_case — **log gap**
- K: upper 0.5 vs lower 0.5 (log_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `32*K**2*log(2*K*T**2/delta)/(1 - p_c)**2 + 4*sqrt(T)/(K - 1) + 4*delta + 8*sqrt(K*T)*(1 + sigma*sqrt(log(T/delta))/p_c) + 2*sqrt(2)*sqrt(T*log(2/delta))` (exact; inherited from kim2025linear Theorem 5) [delta=1/T]
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · K-armed · stochastic contexts · rewards in [0,1] · knows N_exp, context_distribution, function_class (`S-181d244f`, 1 papers): regret, worst_case — **log gap**
- K: upper 0.5 vs lower 0.5 (log_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `sqrt(K*T*log(N_exp/delta))` (O_tilde; inherited from levy2026optimal Theorem 3.1) [delta=1/T]
- best lower: `sqrt(K*T)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(K*T))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(K*T)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · combinatorial · graph_feedback feedback · rewards in [0,1] · knows alpha_G, m · finite (`S-ca39434b`, 1 papers): regret, instance_dependent — **log gap**
- Delta: upper 1 vs lower 1 (log_gap)
- T: upper 0·log^1 vs lower 0 (log_gap)
- d: upper 0 vs lower 0 (log_gap)
- best upper: `kappa*m**2*log(2*T*d/delta)/Delta_dec` (O; inherited from wen2025optimal Theorem 7) [delta=1/T]
- best lower: `Min(m/Delta_star, Delta_star*T*m)` (Omega; inherited from wen2025optimal Theorem 2 (L2))
- relies on inherited bounds: True

## stochastic · linear (finite actions) · adversarial contexts · conditionally_subgaussian · time_varying_action_sets · finite (`S-403cb38b`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^0.75 vs lower 0.5·log^0.5 (log_gap)
- d: upper 0.5 vs lower 0.5 (log_gap)
- best upper: `130*(K*log(2*K*T + 1))**(1/4)*sqrt(T*d*log(T/d + 1))` (exact; inherited from jin2026nearly Corollary 17)
- best lower: `sqrt(T*d*log(n_act)*log(T/d))` (Omega; inherited from li2019nearlyminimax Theorem 2); `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 10); `d*sqrt(T*eps_c*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 21)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · bounded_pm1 · finite (`S-54ca6a61`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0.5 vs lower 0.5 (tight)
- best upper: `2*sqrt(3)*sqrt(T*d*log(K))` (exact; inherited from bubeck2012minimax Theorem 4); `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1); `sqrt(T*d*log(K))` (O; inherited from dann2023blackbox Corollary 12)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · rewards in [0,1] · finite (`S-202299c4`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (tight)
- d: upper 0 vs lower 0.5 (unresolved)
- best upper: `2*sqrt(3)*sqrt(T*d*log(K))` (exact; inherited from bubeck2012minimax Theorem 4); `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1); `sqrt(T*d*log(K))` (O; inherited from dann2023blackbox Corollary 12)
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · stochastic contexts · conditionally_subgaussian · knows n_act · finite (`S-23018efe`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `130*(K*log(2*K*T + 1))**(1/4)*sqrt(T*d*log(T/d + 1))` (exact; inherited from jin2026nearly Corollary 17); `d*sqrt(T*log(T/delta))` (O; inherited from hanna2022contexts Corollary 1) [delta=1/T]
- best lower: `sqrt(T*d)/8` (exact; inherited from kim2022squeeze Theorem 5.6)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · stochastic contexts · subgaussian · knows L_feat, S, sigma · finite (`S-09fca7d5`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^1 vs lower 0.5 (log_gap)
- best upper: `sqrt(T*d*log(L_feat*T/(d*lam) + 1))*(S*sqrt(lam) + sigma*sqrt(d*log(L_feat*T**2/(d*lam) + T)))` (O; inherited from cella2020meta Corollary 1); `sqrt(T)*d*log(T)` (O; inherited from hanna2021solving Lemma 1)
- best lower: `sqrt(T*d)/8` (exact; inherited from kim2022squeeze Theorem 5.6)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · subgaussian · knows S, sigma · finite (`S-ce9ba867`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 0 vs lower 0.5 (unresolved)
- best upper: `Min(K*sqrt(T)/d, sqrt(T)*d + T*sqrt(d)*eps_star)` (O_tilde; inherited from pacchiano2020model Theorem 6.1); `32*K**2*log(2*T**2*d/delta)/(1 - p_c)**2 + 4*sqrt(T)/(K - 1) + 4*delta + 8*sqrt(K*T)*(1 + sigma*sqrt(log(T/delta))/p_c) + 2*sqrt(2)*sqrt(T*log(2/delta))` (exact; inherited from kim2025linear Theorem 5) [delta=1/T]; `2*sqrt(2)*sqrt(T*d*log(T)*Max(128*d*log(T)*log(T**2/delta), 64*log(T**2/delta)**2/9))` (exact; inherited from dani2008stochastic Theorem 2) [delta=1/T]
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · linear (finite actions) · subgaussian · knows sigma · finite (`S-7ee304a4`, 1 papers): regret, worst_case — **log gap**
- K: upper 0 vs lower 0 (log_gap)
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 0 vs lower 0.5 (unresolved)
- best upper: `Min(K*sqrt(T)/d, sqrt(T)*d + T*sqrt(d)*eps_star)` (O_tilde; inherited from pacchiano2020model Theorem 6.1); `32*K**2*log(2*T**2*d/delta)/(1 - p_c)**2 + 4*sqrt(T)/(K - 1) + 4*delta + 8*sqrt(K*T)*(1 + sigma*sqrt(log(T/delta))/p_c) + 2*sqrt(2)*sqrt(T*log(2/delta))` (exact; inherited from kim2025linear Theorem 5) [delta=1/T]; `2*sqrt(2)*sqrt(T*d*log(T)*Max(128*d*log(T)*log(T**2/delta), 64*log(T**2/delta)**2/9))` (exact; inherited from dani2008stochastic Theorem 2) [delta=1/T]
- best lower: `sqrt(T*d)` (Omega; inherited from foster2021statistical Section 5.1.3 (Regret lower bound paragraph, via Proposition prop:mab_lower and Theorem thm:lower_main_expectation)); `Min(T, sqrt(T*d))/20` (exact; inherited from auer2002exp3 Theorem 5.1); `sqrt(T*d)` (Omega; inherited from slivkins2019introduction Theorem 21)
- relies on inherited bounds: True

## stochastic · linear · Gaussian · bayesian_prior · knows L_feat, prior, sigma · sphere (`S-7dbf9d67`, 1 papers): bayesian_regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `L_feat*d*sqrt(tr_Sigma0) + sqrt(T)*d*sigma` (O_tilde; inherited from zhu2026prior Corollary 2)
- best lower: `0.006*sqrt(T)*d` (exact; inherited from rusmevichientong2010linear Theorem 2.1)
- relies on inherited bounds: True

## stochastic · linear · adversarial contexts · conditionally_subgaussian · time_varying_action_sets · knows L_feat, S, sigma · arbitrary compact (`S-f0deac76`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^1 vs lower 0.5·log^0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `sqrt(T*d*log(L_feat*T/(d*lam) + 1))*(S*sqrt(lam) + sigma*sqrt(d*log(L_feat*T**2/(d*lam) + T)))` (O; inherited from cella2020meta Corollary 1); `sqrt(T)*d*log(T)` (O; inherited from hanna2021solving Lemma 1)
- best lower: `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 10); `d*sqrt(T*eps_c*log(T))` (Omega; inherited from li2019nearlyminimax Theorem 21); `d*sqrt(T*log(T))` (Omega; inherited from li2019nearlyminimax Corollary 23)
- relies on inherited bounds: True

## stochastic · linear · bounded_pm1 · arbitrary compact (`S-05a648a9`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T)*d/10` (exact; inherited from dani2008stochastic Theorem 3)
- relies on inherited bounds: True

## stochastic · linear · bounded_pm1 · knows sigma · arbitrary compact (`S-ed62bbc6`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `sqrt(T)*d` (O_tilde; inherited from wei2026follow Theorem 1)
- best lower: `sqrt(T)*d/10` (exact; inherited from dani2008stochastic Theorem 3)
- relies on inherited bounds: True

## stochastic · linear · conditionally_subgaussian · knows S, sigma (`S-5caaac72`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^1.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `2*sqrt(2)*sqrt(T*d*log(T)*Max(128*d*log(T)*log(T**2/delta), 64*log(T**2/delta)**2/9))` (exact; inherited from dani2008stochastic Theorem 2) [delta=1/T]
- best lower: `sqrt(T)*d/10` (exact; inherited from dani2008stochastic Theorem 3); `sqrt(T)*(d - 1)` (Omega; inherited from shamir2015complexity Theorem 3); `sqrt(T)*(d - 1)` (Omega; inherited from shamir2015complexity Theorem 6)
- relies on inherited bounds: True

## stochastic · linear · stochastic contexts · conditionally_subgaussian · time_varying_action_sets · knows context_distribution · arbitrary compact (`S-98bc00f9`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^0.5 vs lower 0.5 (log_gap)
- best upper: `d*sqrt(T*log(T/delta))` (O; inherited from hanna2022contexts Corollary 1) [delta=1/T]
- best lower: `sqrt(T*d)/8` (exact; inherited from kim2022squeeze Theorem 5.6)
- relies on inherited bounds: True

## stochastic · linear · subgaussian · arbitrary compact (`S-6b07c33e`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^1.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `2*sqrt(2)*sqrt(T*d*log(T)*Max(128*d*log(T)*log(T**2/delta), 64*log(T**2/delta)**2/9))` (exact; inherited from dani2008stochastic Theorem 2) [delta=1/T]
- best lower: `sqrt(T)*d*r_rank` (Omega; inherited from lu2020rank Theorem 6)
- relies on inherited bounds: True

## stochastic · linear · subgaussian · ellipsoid (`S-8eecdad2`, 1 papers): regret, worst_case — **log gap**
- T: upper 0.5·log^1.5 vs lower 0.5 (log_gap)
- d: upper 1 vs lower 1 (log_gap)
- best upper: `2*sqrt(2)*sqrt(T*d*log(T)*Max(128*d*log(T)*log(T**2/delta), 64*log(T**2/delta)**2/9))` (exact; inherited from dani2008stochastic Theorem 2) [delta=1/T]
- best lower: `sqrt(T)*d*r_rank` (Omega; inherited from lu2020rank Theorem 6)
- relies on inherited bounds: True

