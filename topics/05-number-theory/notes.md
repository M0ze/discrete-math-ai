# 05 — Number Theory and Modular Arithmetic — notes


## 1. Divisibility and primes

a divides b (a | b) if b = ak for some integer k. A prime has exactly two
positive divisors, 1 and itself. The fundamental theorem of arithmetic: every
integer greater than 1 factors uniquely into primes, up to order.

Example: 60 = 2²·3·5. Unique.

## 2. Greatest common divisor

gcd(a, b) is the largest integer dividing both. The Euclidean algorithm:

gcd(a, b) = gcd(b, a mod b), until the remainder is 0; the last nonzero remainder
is the gcd.

Example: gcd(252, 105). 252 = 2·105 + 42; 105 = 2·42 + 21; 42 = 2·21 + 0, so
gcd = 21.

The algorithm is fast: the remainder shrinks quickly, and the number of steps is
logarithmic in the smaller input.

## 3. Modular arithmetic

a ≡ b (mod m) means m divides a − b. You can add, subtract and multiply
congruences. You can usually not divide directly: dividing by k requires k to be
invertible modulo m, i.e. gcd(k, m) = 1.

Example: mod 7, 3·5 = 15 ≡ 1, so 3⁻¹ = 5. Check: 3·5 = 15 ≡ 1 (mod 7).

An inverse exists exactly when gcd(a, m) = 1. The extended Euclidean algorithm
finds it.

## 4. Fermat and Euler

- Fermat's little theorem: if p is prime and gcd(a, p) = 1, then a^(p−1) ≡ 1 (mod p).
- Euler's theorem: if gcd(a, n) = 1, then a^φ(n) ≡ 1 (mod n), where φ(n) is the
  number of integers 1 ≤ k ≤ n with gcd(k, n) = 1. For prime p, φ(p) = p − 1.

These underpin public-key cryptography: the arithmetic is easy forward, hard to
invert without a secret (the factorisation or discrete-log problem).

## 5. Chinese remainder theorem (idea)

If the moduli are pairwise coprime, a system of congruences x ≡ a₁ (mod m₁),
..., x ≡ a_k (mod m_k) has a unique solution modulo the product m₁...m_k. It lets
you work modulo a large number by working modulo smaller coprime pieces. It is
used in cryptography and in some algorithms for efficiency.

## 6. Hashing and collisions

A hash function maps input to a fixed-size value, often computed modulo a table
size. Two different inputs can share a hash (a collision). Good tables use
modulo arithmetic and handle collisions. The birthday problem tells you collisions
appear much sooner than intuition suggests: with 365 days, a shared birthday is
likely by 23 people; with N possible hash values, collisions become likely well
before N inputs.

## 7. A caution

Number theory is deep and easy to get wrong in security. Use standard libraries;
do not invent your own cryptosystem. The point of this topic is to read and
understand the arithmetic, not to build cryptography from scratch.

