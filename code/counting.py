"""Counting, binomial coefficients, inclusion-exclusion and the birthday approximation."""
from math import comb, perm, exp, log2


def ways_with_repetition(alphabet, length):
    return alphabet ** length


def ways_without_repetition(alphabet, length):
    result = 1
    for i in range(length):
        result *= alphabet - i
    return result


def birthday_match_probability(n, days=365):
    """P(at least one shared birthday) assuming independent uniform days."""
    no_match = 1.0
    for i in range(n):
        no_match *= (days - i) / days
    return 1 - no_match


def main():
    print("4-char codes from 26 letters:")
    print("  with repetition:   ", ways_with_repetition(26, 4))
    print("  without repetition:", ways_without_repetition(26, 4))

    print("\nBinomial checks:")
    print("  C(10,3) =", comb(10, 3), " C(10,7) =", comb(10, 7))
    print("  sum of C(8,k) for k=0..8 =", sum(comb(8, k) for k in range(9)), "(should be 2^8 =", 2 ** 8, ")")

    print("\nNumbers 1..200 divisible by 2 or 5:",
          len([x for x in range(1, 201) if x % 2 == 0 or x % 5 == 0]),
          "(inclusion-exclusion: 100 + 40 - 20 =", 100 + 40 - 20, ")")

    print("\nBirthday collision probability:")
    for n in (10, 23, 41, 57):
        print(f"  n={n:2d}: {birthday_match_probability(n):.3f}")


if __name__ == "__main__":
    main()
