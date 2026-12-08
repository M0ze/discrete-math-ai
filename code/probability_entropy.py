"""Bayes, entropy, cross-entropy and a binomial calculation. Standard library only."""
import math


def bayes_positive(prior, sensitivity, false_positive_rate):
    """P(disease | positive) for a test with the given characteristics."""
    p_pos = prior * sensitivity + (1 - prior) * false_positive_rate
    return prior * sensitivity / p_pos


def entropy(probs):
    return -sum(p * math.log2(p) for p in probs if p > 0)


def cross_entropy(p, q):
    return -sum(pi * math.log2(qi) for pi, qi in zip(p, q) if pi > 0)


def binomial_pmf(n, k, p):
    from math import comb
    return comb(n, k) * (p ** k) * ((1 - p) ** (n - k))


def main():
    print("Bayes: prior 0.001, sensitivity 0.99, false positive 0.01")
    print("  P(disease | positive) =", round(bayes_positive(0.001, 0.99, 0.01), 4))

    print("\nEntropy (bits):")
    print("  fair coin:", round(entropy([0.5, 0.5]), 4))
    print("  p=0.9:", round(entropy([0.9, 0.1]), 4))

    print("\nCross-entropy for one-hot label with prediction 0.9:")
    print("  ", round(cross_entropy([1, 0], [0.9, 0.1]), 4))

    print("\nBinomial: P(exactly 5 heads in 10 fair flips) =",
          round(binomial_pmf(10, 5, 0.5), 4))


if __name__ == "__main__":
    main()
