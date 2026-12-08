# 07 — Discrete Probability and Information — solutions

Worked answers. Check your reasoning against these, not just the final number.


1. P(even) = 3/6 = 1/2. P(even | >3) = P({4,6}) / P({4,5,6}) = (2/6)/(3/6) = 2/3.

2. Yes, independent: P(H,H) = 1/4 = (1/2)(1/2). Two ways: multiplication rule
   and the direct count. Independence means the first outcome does not change the
   probability of the second.

3. P(D|+) ≈ 0.00099/0.01098 ≈ 0.09, about 9%. It is low because the disease is
   rare: most positives come from the large healthy group's false positives,
   even with a small false-positive rate. Always state the base rate.

4. E[X] = 1(0.2) + 2(0.5) + 3(0.3) = 0.2 + 1 + 0.9 = 2.1. E[X²] = 1(0.2) +
   4(0.5) + 9(0.3) = 0.2 + 2 + 2.7 = 4.9. Var = 4.9 − 2.1² = 4.9 − 4.41 = 0.49.

5. E = np = 5, Var = np(1−p) = 10(0.5)(0.5) = 2.5. P(exactly 5) = C(10,5)
   (0.5)^10 = 252/1024 ≈ 0.246.

6. Fair coin: −(0.5 log₂ 0.5 + 0.5 log₂ 0.5) = 1 bit. p = 0.9: −(0.9 log₂ 0.9 +
   0.1 log₂ 0.1) ≈ −(0.9(−0.152) + 0.1(−3.322)) ≈ 0.137 + 0.332 = 0.469 bits.
   The biased outcome is more predictable, so less entropy.

7. With one-hot labels, the true class has probability 1, so the cross-entropy
   reduces to −log q(true class). Maximising the likelihood of the observed
   labels is the same as minimising that sum.

8. Example joint: p(1,1)=0.2, p(1,2)=0.3, p(2,1)=0.1, p(2,2)=0.4. Marginal of X:
   p(1)=0.5, p(2)=0.5. p(X=1 | Y=2) = 0.3/(0.3+0.4) = 3/7. Check that the
   conditionals sum to 1.

9. It assumes the next state depends only on the current state, not the whole
   history. That is too strong when long-range context matters; that is why
   models use memory, hidden states or attention over the whole sequence.

10. Two equally likely symbols: −log₂(1/2) = 1 bit each. With p = 0.99 for one
    symbol, that symbol carries −log₂(0.99) ≈ 0.0145 bits, and the other about
    6.6 bits, so the average entropy drops (to about 0.08 bits). Predictability
    means less information per symbol.

