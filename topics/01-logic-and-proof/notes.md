# 01 — Logic and Proof — notes


## 1. Propositions

A **proposition** is a statement that is either true (T) or false (F), not both.
"2 is even" is a proposition. "Close the door" is not (it is a command). "Is it
raining?" is not (a question).

Let p and q be propositions. The basic connectives:

| Name | Symbol | Reading | True when |
|---|---|---|---|
| Negation | ¬p | not p | p is false |
| Conjunction | p ∧ q | p and q | both true |
| Disjunction | p ∨ q | p or q (or both) | at least one true |
| Implication | p → q | if p then q | false only when p true, q false |
| Biconditional | p ↔ q | p if and only if q | both same truth value |

The implication row surprises people. "If it rains, the ground is wet" is not
falsified by a dry day with no rain. An implication is only broken when the
promise is made and then ignored: rain (p true) and dry ground (q false).

## 2. Truth tables and equivalence

Build a table with one column per propositional variable and one per subformula.
Two formulas are **logically equivalent** (p ≡ q) when they have the same truth
value in every row.

Useful equivalences:

- ¬(p ∧ q) ≡ ¬p ∨ ¬q  (De Morgan)
- ¬(p ∨ q) ≡ ¬p ∧ ¬q  (De Morgan)
- p → q ≡ ¬p ∨ q
- p → q ≡ ¬q → ¬p  (contrapositive; the converse q → p is not equivalent)

Worked example: show (p ∧ q) → p is a tautology.

| p | q | p ∧ q | (p ∧ q) → p |
|---|---|---|---|
| T | T | T | T |
| T | F | F | T |
| F | T | F | T |
| F | F | F | T |

The last column is always T, so the formula is always true. It says: if p and q
hold, then p holds. That is a law of thought, not a discovery about data.

## 3. Quantifiers

- ∀ x, P(x) — "for all x, P(x)".
- ∃ x, P(x) — "there exists at least one x".

Negation flips both the quantifier and the claim:

- ¬(∀ x, P(x)) ≡ ∃ x, ¬P(x)
- ¬(∃ x, P(x)) ≡ ∀ x, ¬P(x)

So "all students passed" negates to "some student did not pass", not "all
students failed". This is the single most common quantifier error.

## 4. Three proof shapes

**Direct.** Assume the hypothesis, reason to the conclusion.
Example: if n is even, then n = 2k for some integer k, so n² = 4k² = 2(2k²),
which is even.

**Contrapositive.** To prove p → q, prove ¬q → ¬p.
Example: if n² is even, then n is even. Prove the contrapositive: if n is odd,
n = 2k+1, so n² = 4k²+4k+1 = 2(2k²+2k)+1, which is odd. Done.

**Contradiction.** Assume the negation, derive an impossibility.
Example: √2 is irrational. Suppose √2 = a/b with a, b integers with no common
factor. Then 2b² = a², so a² is even, so a is even, say a = 2k. Then
4k² = 2b², so b² = 2k², so b is even. Both a and b are even — contradiction
with the assumption that they share no factor.

## 5. Induction

To prove P(n) for all n ≥ n₀:

1. **Base:** prove P(n₀).
2. **Step:** assume P(k) (inductive hypothesis) and prove P(k+1).

Example: 1 + 2 + ... + n = n(n+1)/2.

- Base n=1: 1 = 1·2/2 = 1. OK.
- Step: assume the sum to k equals k(k+1)/2. Then the sum to k+1 is
  k(k+1)/2 + (k+1) = (k+1)(k/2 + 1) = (k+1)(k+2)/2. That is the formula for
  k+1.

Strong induction lets you assume P(n₀) ... P(k) to prove P(k+1). Use it when
the step depends on more than the previous case, e.g. proving every integer
n ≥ 2 has a prime factor: if n is prime, done; if n = ab with 1 < a < b, then
a has a prime factor by the induction hypothesis, and that factor also divides n.

## 6. Common mistakes

- Proving the converse instead of the implication.
- Assuming the conclusion.
- No base case, or a base case that does not match the domain.
- Induction step that only works for some k (e.g. dividing by something that
  might be zero).
- "It works for 1, 2 and 3, so it is always true" — evidence, not proof.

