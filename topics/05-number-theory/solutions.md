# 05 — Number Theory and Modular Arithmetic — solutions

Worked answers. Check your reasoning against these, not just the final number.


1. 1071 = 2·462 + 147; 462 = 3·147 + 21; 147 = 7·21 + 0. gcd = 21.

2. Solve 7k ≡ 1 (mod 26). 26 = 3·7 + 5; 7 = 1·5 + 2; 5 = 2·2 + 1. Back-substitute:
   1 = 5 − 2·2 = 5 − 2(7 − 5) = 3·5 − 2·7 = 3(26 − 3·7) − 2·7 = 3·26 − 11·7.
   So −11·7 ≡ 1 (mod 26), and the inverse is 26 − 11 = 15. Check 7·15 = 105 = 4·26 + 1.

3. 3⁶ ≡ 1 (mod 7) by Fermat (p = 7). 10 = 6 + 4, so 3¹⁰ ≡ 3⁴ = 81 ≡ 4 (mod 7).

4. Multiples of 2: 49. Multiples of 3: 33. Multiples of 6: 16. So 49 + 33 − 16 = 66.

5. gcd(2, 6) = 2 ≠ 1. An inverse would need 2k ≡ 1 (mod 6), i.e. 2k − 1 divisible
   by 6, but 2k − 1 is always odd and 6 is even, impossible.

6. If the moduli are pairwise coprime, the system has a unique solution modulo
   their product. Example: x ≡ 2 (mod 3), x ≡ 3 (mod 5). x = 8 works (8 mod 3 = 2,
   8 mod 5 = 3), unique mod 15.

7. Let a = 6x, b = 6y with gcd(x, y) = 1. Then lcm = 6xy = 180, so xy = 30.
   Coprime pairs with product 30: (1, 30), (2, 15), (3, 10), (5, 6). So pairs
   include (6, 180), (12, 90), (18, 60), (30, 36).

8. A hash maps arbitrary input to a small index, so lookups can be fast on average
   instead of scanning a list. A collision is when two different inputs map to the
   same index; the table must store and compare both.

9. 2¹⁰ ≡ 1 (mod 11) by Fermat. 100 = 10·10, so 2¹⁰⁰ ≡ 1¹⁰ ≡ 1 (mod 11).

10. A break may be invisible and total, and the security argument is usually
    subtle (hardness assumptions, implementations, side channels). Standard
    libraries and reviewed protocols exist precisely because this is not a
    place to experiment. Use the theory to understand, not to replace tested code.

