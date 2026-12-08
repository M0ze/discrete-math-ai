# 06 — Recurrences and Algorithmic Analysis — notes


## 1. What a recurrence is

A recurrence defines a sequence in terms of earlier terms, together with base
cases. Example: T(0) = 1, T(n) = T(n−1) + 1. The solution is T(n) = n + 1.

In algorithms, T(n) usually means the number of operations on input size n.

## 2. Unrolling

Repeatedly substitute until you see a pattern.

T(n) = T(n−1) + 1
     = T(n−2) + 2
     = ...
     = T(0) + n = 1 + n.

## 3. Linear homogeneous recurrences

For a_n = c₁a_{n−1} + ... + c_k a_{n−k}, try a_n = rⁿ. Then
rⁿ = c₁r^{n−1} + ... + c_k r^{n−k}, so divide by r^{n−k}:
r^k = c₁r^{k−1} + ... + c_k, a polynomial (the characteristic equation).

Example: Fibonacci F(n) = F(n−1) + F(n−2), F(0)=0, F(1)=1.
Characteristic equation r² = r + 1, so r² − r − 1 = 0, roots
(1 ± √5)/2. The solution is a combination of r₁ⁿ and r₂ⁿ chosen to fit the
bases. You do not need the closed form to know it grows like φⁿ/φ^... (the
golden ratio base); that is enough to say it is exponential.

## 4. Divide and conquer

Merge sort: T(n) = 2T(n/2) + n. The +n is the merge work. Unrolling:
T(n) = 2T(n/2) + n
     = 4T(n/4) + 2n
     = ...
     = 2^k T(n/2^k) + k·n.
With n/2^k = 1, k = log₂ n, so T(n) = n·T(1) + n log₂ n = Θ(n log n).

Binary search: T(n) = T(n/2) + 1, so T(n) = Θ(log n).

The Master theorem gives the answer for T(n) = aT(n/b) + f(n) by comparing
n^{log_b a} with f(n). You can use it as a tool; you do not need to prove it
to use it correctly, but you should check the conditions.

## 5. Dynamic programming

DP solves problems with overlapping subproblems and optimal substructure by
storing results instead of recomputing.

Memoisation: top-down, recurse and cache. Tabulation: bottom-up fill a table.

Example: coin change (minimum coins) and Fibonacci (obviously). The Fibonacci
naive recursion is exponential because it recomputes the same values; with a
cache it becomes linear.

Example of the pattern: if cost(i) depends on cost(i−1) and cost(i−2), store
both and move forward. That turns a tree of calls into a loop.

## 6. Why the base cases and assumptions matter

A recurrence is only as good as its base cases and its assumptions about n.
If the step assumes n is even, or that n/2 is an integer, the analysis must say
so. Asymptotic notation (Θ, O, Ω) describes growth, not exact counts; use the
right one for the claim.

