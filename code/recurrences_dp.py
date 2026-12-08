"""Fibonacci: naive vs memoized vs tabulated, plus a coin-change DP. Standard library only."""
import sys


def fib_naive(n):
    if n < 2:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


def fib_memo(n, memo=None):
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n < 2:
        return n
    memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


def fib_table(n):
    if n < 2:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def coin_change(coins, amount):
    """Minimum number of coins, or -1 if impossible. Bottom-up DP."""
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total and dp[total - coin] + 1 < dp[total]:
                dp[total] = dp[total - coin] + 1
    return -1 if dp[amount] == float("inf") else dp[amount]


def main():
    n = 30
    sys.setrecursionlimit(10000)
    print("fib(30):", fib_naive(n), fib_memo(n), fib_table(n))
    assert fib_naive(n) == fib_memo(n) == fib_table(n)

    print("coin change for 11 with [1,2,5]:", coin_change([1, 2, 5], 11), "(expected 3)")
    print("coin change for 7 with [2,4]:", coin_change([2, 4], 7), "(expected -1)")


if __name__ == "__main__":
    main()
