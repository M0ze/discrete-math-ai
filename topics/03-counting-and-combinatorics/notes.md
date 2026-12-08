# 03 — Counting and Combinatorics — notes


## 1. The counting principle

If a task can be done in m ways and a second independent task in n ways, the
pair can be done in m·n ways. This extends to any number of stages.

Example: a 4-digit PIN with digits 0–9 and repetition allowed has 10⁴ = 10,000
possibilities. Without repetition: 10·9·8·7.

## 2. Permutations and combinations

- Permutation (order matters): P(n, r) = n!/(n−r)!.
- Combination (order does not matter): C(n, r) = n!/(r!(n−r)!) = C(n, n−r).

Example: from 5 people, a 3-person ordered list has P(5,3) = 5·4·3 = 60. An
unordered 3-person group has C(5,3) = 10.

The binomial coefficient is written C(n,r) or (n choose r) or
  n! / (r!(n−r)!).

## 3. Binomial theorem

(1 + x)ⁿ = Σ_{k=0..n} C(n,k) x^k.

Setting x = 1 gives Σ_{k=0..n} C(n,k) = 2ⁿ: every subset is a choice of
include-or-exclude for each of n elements. That is a useful sanity check.

Recurrence: C(n, k) = C(n−1, k−1) + C(n−1, k) (Pascal's rule). It follows by
asking whether a particular element is in the subset or not.

## 4. Inclusion–exclusion

For two sets: |A ∪ B| = |A| + |B| − |A ∩ B|. The intersection was counted
twice, so subtract one copy.

For three: |A ∪ B ∪ C| = |A| + |B| + |C| − |A∩B| − |A∩C| − |B∩C| + |A∩B∩C|.

Example: from 1 to 100, count numbers divisible by 2 or 3. 50 + 33 − 16 = 67.

## 5. Pigeonhole

If n objects go into m boxes and n > m, at least one box holds at least two
objects. A stronger form: at least ⌈n/m⌉.

Classic use: in any group of 13 people, two share a birth month (13 > 12). It
does not say which two or that it is likely — only certain.

The birthday problem shows the difference between "certain" and "likely": in a
group of 23, the probability of a shared birthday exceeds 1/2, even though
23 is far below 365. The count is C(23,2) pairs, each of which could collide.

## 6. Stars and bars (brief)

The number of ways to distribute r identical items into n distinct boxes is
C(r + n − 1, n − 1). This counts weak compositions. It is useful for
"how many ways to choose counts that sum to a total", not for distinct items.

