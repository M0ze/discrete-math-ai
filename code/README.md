# Code

Standard library only. Each script is self-contained and prints a demo plus a
few assertions where useful. Run any of them from the repository root:

    python3 code/script_name.py

| Script | What it shows |
|---|---|
| `logic_truth_table.py` | Truth table for an implication, a tautology check, De Morgan verification |
| `counting.py` | Permutations, combinations, binomial sums, inclusion-exclusion, birthday probabilities |
| `graph_bfs.py` | BFS distances, the handshaking lemma, tree edge-count and connectivity checks |
| `modular_hashing.py` | Euclid's algorithm, modular inverses, modular exponentiation, a hash table with collisions |
| `recurrences_dp.py` | Fibonacci naive/memoized/tabulated, and a coin-change dynamic program |
| `probability_entropy.py` | Bayes with a base rate, entropy, cross-entropy, binomial pmf |

These are teaching tools, not production code. The hash table and the
cryptographic-looking examples are there to make ideas visible; do not use them
for security.
