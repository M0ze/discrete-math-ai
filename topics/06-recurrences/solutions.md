# 06 — Recurrences and Algorithmic Analysis — solutions

Worked answers. Check your reasoning against these, not just the final number.


1. T(n) = T(0) + 3n = 2 + 3n.

2. a(n) = 4ⁿ·a(0) = 4ⁿ. It grows exponentially (base 4).

3. r² = r + 1 gives r² − r − 1 = 0, so r = (1 ± √5)/2. The larger root is
   (1 + √5)/2, the golden ratio, about 1.618. Growth is exponential in that base.

4. T(n) = 2T(n/2) + n = 4T(n/4) + 2n = ... = 2^k T(n/2^k) + kn.
   At n/2^k = 1, k = log₂ n, so T(n) = nT(1) + n log₂ n = Θ(n log n).

5. T(n) = T(n/2) + 1 = T(n/4) + 2 = ... = T(n/2^k) + k. With n/2^k = 1,
   k = log₂ n, so T(n) = Θ(log n). Each step halves the problem, so the number
   of steps is the number of times you can halve before reaching 1.

6. Memoisation is top-down with a cache, natural when only some states are
   reached. Tabulation is bottom-up, natural when the states form a clear order
   and most will be used. Both avoid recomputation; the difference is direction
   and memory access pattern.

7. For F(6) naïvely, F(3) is computed twice (once in each branch of the tree),
   and the total work is exponential. Caching each value once reduces the work
   to linear in n.

8. Here n^{log_b a} = n^{log₂ 3} ≈ n^1.585, and f(n) = n² grows faster. Since
   f(n) dominates by a polynomial factor, T(n) = Θ(n²) in this case. Check the
   regularity condition if you use the theorem formally; the intuition is that
   the combining work dominates the recursive work.

9. The base case must be reachable from the recurrence. If the step can never
   reach the stated base, the argument proves nothing about the actual domain;
   the formula may still be defined but the proof does not cover the cases you
   care about.

10. DP stores results for overlapping subproblems, so each is computed once
    instead of exponentially many times. That can change the cost from
    exponential to polynomial, depending on the number of distinct states and
    the work per state.

