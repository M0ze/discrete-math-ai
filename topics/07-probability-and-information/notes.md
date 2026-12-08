# 07 — Discrete Probability and Information — notes


## 1. Axioms

A probability space is (S, P) where S is the sample space and P assigns a
number to each event with: 0 ≤ P(E) ≤ 1; P(S) = 1; and for disjoint events,
P(E ∪ F) = P(E) + P(F). From these follow P(∅) = 0, P(Eᶜ) = 1 − P(E), and
P(E ∪ F) = P(E) + P(F) − P(E ∩ F).

## 2. Conditional probability and Bayes

P(E | F) = P(E ∩ F) / P(F), for P(F) > 0.

Multiplication rule: P(E ∩ F) = P(E | F)P(F). If E and F are independent,
P(E ∩ F) = P(E)P(F).

Bayes: P(A | B) = P(B | A)P(A) / P(B). This reverses a conditional, which is
exactly what diagnosis and classification do: given the evidence, what is the
probability of the cause?

Example: a disease affects 1 in 1,000 people. A test has 99% sensitivity
(detects the disease) and 1% false positive rate. P(disease | positive) is not
99%. With P(D) = 0.001, P(+ | D) = 0.99, P(+ | no D) = 0.01:
P(+) = 0.001·0.99 + 0.999·0.01 ≈ 0.00099 + 0.00999 ≈ 0.01098.
P(D | +) ≈ 0.00099 / 0.01098 ≈ 0.09. About 9%, not 99%. That is Bayes in one
line, and it is why base rates matter.

## 3. Random variables and expectation

A discrete random variable X takes values on a countable set. Its probability
mass function p(x) = P(X = x) is nonnegative and sums to 1.

Expectation: E[X] = Σ x·p(x). It is a weighted average, not necessarily a value
X can take. Variance: Var(X) = E[(X − E[X])²] = E[X²] − (E[X])².

Linearity: E[X + Y] = E[X] + E[Y] always. Independence is not needed for that.
For independent X, Y: Var(X + Y) = Var(X) + Var(Y).

## 4. Common distributions

- Uniform on n values: p = 1/n.
- Bernoulli(p): 1 with p, 0 with 1−p. E = p, Var = p(1−p).
- Binomial(n, p): number of successes in n independent trials. E = np,
  Var = np(1−p).
- Geometric(p): trials until the first success. E = 1/p.
- Poisson(λ): counts of rare events in a fixed interval. E = Var = λ.

## 5. Joint, marginal, conditional

For discrete X, Y: p(x, y) is the joint. p(x) = Σ_y p(x, y) is the marginal.
p(x | y) = p(x, y)/p(y). Independence means p(x, y) = p(x)p(y).

## 6. Entropy and information

Information content of an outcome with probability p: I = −log₂ p, measured in
bits. Rare outcomes carry more information.

Entropy: H(X) = −Σ p(x) log₂ p(x). It measures the average uncertainty
produced by X. Maximum for a uniform distribution; zero if one outcome is
certain. Entropy is central to decision trees (information gain) and to
cross-entropy losses.

Cross-entropy between a true distribution p and a model q: −Σ p(x) log q(x).
Minimising it pushes q toward p. For one-hot labels this is the usual
log-loss. KL divergence measures the extra cost of using q instead of p; it is
non-negative and zero only when they agree.

## 7. Maximum likelihood and Markov chains (brief)

Maximum likelihood estimates parameters by choosing the values that make the
observed data most probable. It leads to formulas such as the sample mean for a
Gaussian and the observed frequency for a Bernoulli.

A Markov chain is a sequence of states where the next state depends only on the
current one (the Markov property). Transition probabilities form a matrix; the
stationary distribution is the long-run behaviour. This appears in HMMs, MCMC
and some recommendation models.

