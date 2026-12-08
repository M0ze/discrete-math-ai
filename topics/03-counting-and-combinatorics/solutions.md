# 03 — Counting and Combinatorics — solutions

Worked answers. Check your reasoning against these, not just the final number.


1. With repetition: 26⁴ = 456,976. Without: 26·25·24·23 = 358,800.

2. C(20,5) = 20!/(5!15!) = 15,504.

3. P(10,3) = 10·9·8 = 720.

4. C(10,3) = 120 and C(10,7) = 120. They are equal, as expected from
   C(n,r) = C(n,n−r): choosing 3 to include is the same as choosing 7 to exclude.

5. (x + y)³ = x³ + 3x²y + 3xy² + y³. Coefficients 1, 3, 3, 1 sum to 8 = 2³.

6. Divisible by 2: 100. By 5: 40. By both (10): 20. So 100 + 40 − 20 = 120.

7. 13 people, 12 months. By pigeonhole, at least two share a month. That proves
   certainty of a shared month, nothing about birthdays. A shared birthday is
   not certain in 23 people; it is merely more likely than not, which is a
   different claim requiring a probability calculation.

8. C(23,2) = 253 pairs. Approximate P(no match) ≈ e^(−253/365) ≈ e^(−0.693) ≈ 0.50,
   so P(match) ≈ 0.50. The exact value is about 0.507. The approximation is
   good here because collisions are rare per pair.

9. Stars and bars with r = 10, n = 4: C(10 + 4 − 1, 4 − 1) = C(13,3) = 286.

10. 36⁶ = 2,176,782,336. log₂ ≈ 21.1 bits. Length increases the base of the
    exponent, so adding one character multiplies the space by 36; adding a
    character type or length is usually a bigger gain than squeezing more
    complexity into the same length.

