# 02 — Sets, Relations and Functions — solutions

Worked answers. Check your reasoning against these, not just the final number.


1. P(A) = {∅, {1}, {2}, {3}, {1,2}, {1,3}, {2,3}, {1,2,3}}; size 8 = 2³.

2. A × B = {(1,a), (1,b), (2,a), (2,b)}; B × A = {(a,1), (a,2), (b,1), (b,2)}.
   They are not equal: the ordered pairs have the components swapped.

3. Reflexive: a − a = 0, even. Symmetric: a − b even implies b − a = −(a − b)
   even. Transitive: if a − b and b − c are even, their sum a − c is even. So R
   is an equivalence relation. The classes are the even numbers and the odd
   numbers (equivalently residue classes mod 2).

4. (a) Yes, injective, not surjective (0 has no preimage in ℕ if ℕ starts at 0;
   state the convention). (b) Yes, a function (exactly one divisor count), but
   neither injective (1 and both primes have two divisors) nor surjective onto
   ℕ (outputs are small). (c) Yes; not injective (1 and 0 both map to 0 if 1 is
   odd), not surjective if 0 is the only even output missing. The point is that
   "rule" and "function" are not the same: a function must be well-defined.

5. Suppose (g ∘ f)(a) = (g ∘ f)(b). Then g(f(a)) = g(f(b)). Since g is
   injective, f(a) = f(b). Since f is injective, a = b. Hence g ∘ f is injective.

6. y = 2x + 1 gives x = (y − 1)/2, so f⁻¹(y) = (y − 1)/2. It is a real number
   for every real y, and f(f⁻¹(y)) = y and f⁻¹(f(x)) = x, so f is bijective.

7. A bijection from A to A is a permutation of the n elements. The first element
   can be chosen in n ways, the next in n−1, and so on, giving n(n−1)...1 = n!.

8. On {1,2,3}, let 1 R 2, 2 R 1, and x R x for all x. Reflexive and symmetric,
   but not transitive: 1 R 2 and 2 R 1 do not give 1 R 1? (that holds) — use
   instead 1 R 2, 2 R 3 without 1 R 3, adding reflexivity and symmetry gives
   1 R 2, 2 R 1, 2 R 3, 3 R 2, and transitivity would force 1 R 3, which is
   absent. It does not partition the set into clean classes.

9. At least 10, because an injection from a 10-element set needs 10 distinct
   images. If |B| < 10, two elements of A would share an image.

10. A Cartesian product makes all possible pairs (one row from each table).
    The selection keeps only the pairs satisfying the join condition, which is
    the natural join. So a join = product, then filter.

