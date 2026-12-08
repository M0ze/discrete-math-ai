# 01 — Logic and Proof — solutions

Worked answers. Check your reasoning against these, not just the final number.


1. (p ∧ q) → r is false only when p ∧ q is true and r is false, i.e. the rows
   (p=T, q=T, r=F). There are four such rows total in the 8-row table, and this
   is the only one with a false final value.

2. p → q is false only when p is true and q is false. ¬p ∨ q is false only when
   ¬p is false (p true) and q is false. Same single false row, so the formulas
   match in every row.

3. ¬(p ∧ (¬q ∨ r)) ≡ ¬p ∨ ¬(¬q ∨ r) ≡ ¬p ∨ (¬¬q ∧ ¬r) ≡ ¬p ∨ (q ∧ ¬r).

4. a) Some student did not pass. b) No cat is black (equivalently, all cats are
   not black). c) It rains and the match is not cancelled.

5. If n is even, n = 2k for some integer k. Then n² = 4k² = 2(2k²), which has
   the form 2m with m = 2k² an integer, so n² is even.

6. Prove the contrapositive: if n is odd, then n² is odd. n = 2k+1 gives
   n² = 4k² + 4k + 1 = 2(2k² + 2k) + 1, which is odd. Hence the contrapositive
   holds, so the original holds.

7. Suppose √2 = a/b with a, b positive integers and gcd(a, b) = 1. Then
   a² = 2b², so a² is even, so a is even: a = 2c. Substituting gives
   4c² = 2b², so b² = 2c², so b is even. Then 2 divides both a and b,
   contradicting gcd(a, b) = 1. Therefore no such fraction exists.

8. Base n=1: 1 = 1·2/2. Inductive step: assume the sum to k is k(k+1)/2. Then
   the sum to k+1 is k(k+1)/2 + (k+1) = (k+1)(k+2)/2, which is the formula at
   k+1.

9. Let n ≥ 2. If n is prime, n is its own prime factor. If n is composite,
   n = ab with 1 < a < n and 1 < b < n. By strong induction, a has a prime
   factor p; since p divides a and a divides n, p divides n. So n has a prime
   factor. The base n=2 is prime.

10. The argument states the step but never proves it. An induction proof must
    show, for an arbitrary k, that P(k) implies P(k+1). Saying "by the same
    calculation" without performing the calculation is not a proof; it may be
    circular or may quietly assume P(k+1). The base case alone proves nothing.

