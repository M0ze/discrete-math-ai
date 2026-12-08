# 02 — Sets, Relations and Functions — notes


## 1. Sets

A set is a collection of distinct objects, written {a, b, c}. Membership:
x ∈ A. Notation: {x | condition}. The empty set is ∅ or {}.

Operations:

- Union: A ∪ B = {x | x ∈ A or x ∈ B}
- Intersection: A ∩ B = {x | x ∈ A and x ∈ B}
- Difference: A \ B = {x | x ∈ A and x ∉ B}
- Complement (relative to a universal set U): Aᶜ = U \ A
- Power set: P(A) is the set of all subsets of A. If |A| = n, then |P(A)| = 2ⁿ.
- Cartesian product: A × B = {(a, b) | a ∈ A, b ∈ B}. |A × B| = |A|·|B|.

Worked example: A = {1, 2}, B = {2, 3}. A ∪ B = {1, 2, 3}; A ∩ B = {2};
A × B = {(1,2), (1,3), (2,2), (2,3)}. P(A) = {∅, {1}, {2}, {1,2}}, size 4 = 2².

## 2. Relations

A relation R on a set A is a subset of A × A. Write a R b for (a, b) ∈ R.

Properties:

- Reflexive: a R a for all a.
- Symmetric: a R b implies b R a.
- Antisymmetric: a R b and b R a imply a = b.
- Transitive: a R b and b R c imply a R c.

An **equivalence relation** is reflexive, symmetric and transitive. It splits A
into equivalence classes that are disjoint and cover A — a partition.

Example: on ℤ, define a ≡ b (mod 3) when 3 divides a − b. This is an equivalence
relation. The classes are ... {..., −3, 0, 3, 6, ...}, {..., −2, 1, 4, 7, ...},
{..., −1, 2, 5, 8, ...}. These are the three residue classes mod 3.

A **partial order** is reflexive, antisymmetric and transitive (e.g. ≤ on ℤ,
or ⊆ on sets). A **total order** also compares every pair.

## 3. Functions

A function f: A → B assigns exactly one element of B to each element of A.

- Injective (one-to-one): f(a) = f(b) implies a = b. No two inputs share an output.
- Surjective (onto): every element of B is the image of some element of A.
- Bijective: both. Then f has an inverse f⁻¹.

Composition: (g ∘ f)(x) = g(f(x)). The image of S ⊆ A under f is f(S) = {f(x) | x ∈ S}.

Example: f: ℤ → ℤ, f(n) = 2n. Injective but not surjective (odd numbers are
missed). g: ℝ → ℝ, g(x) = x³ is bijective. h(x) = x² is neither injective on ℝ
nor surjective onto ℝ (negatives are missed), but is bijective from [0, ∞) to [0, ∞).

## 4. Why the distinctions matter

Counting images: if f is injective from a finite set of size m to a set of size
n, then m ≤ n. This is a tool for impossibility arguments. For example, you
cannot assign distinct labels to more objects than the alphabet allows.

In data work, "same key" is an equivalence relation (same id). If it is not
transitive in practice — different systems use slightly different ids — your
deduplication is not a partition, and you will merge things that should stay
separate. That is a modeling choice with consequences, not just a bug.

