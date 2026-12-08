# Discrete Math for AI and Machine Learning

A practical, example-driven path through the discrete mathematics that actually
shows up in computer science and in machine learning: logic and proof, sets and
relations, counting, graphs, number theory, recurrences, and discrete probability
with information.

It is written to be used, not read passively: every topic has notes, exercises
and worked solutions, and there is runnable Python code for the ideas that can be
computed.

## Who this is for

Learners who can handle basic algebra and want the mathematical backbone of AI/ML
without a four-year prerequisites detour. It assumes no prior discrete math. It
does not replace a full linear algebra or calculus course; see [Scope](#scope)
for what is and is not included.

## What you can do after this

- Read and write simple proofs, including induction, and know where a proof
  argument fails.
- Count without enumerating, and reason about the size of a search space.
- Model relationships as graphs and use BFS/DFS and shortest-path ideas.
- Work with modular arithmetic, gcd and modular inverses.
- Analyse the growth of recursive algorithms and recognise dynamic programming.
- Compute and interpret conditional probabilities, entropy and cross-entropy,
  and connect them to Naive Bayes, decision trees and log-loss.

## Structure

```
discrete-math-ai/
├── README.md
├── ROADMAP.md          an 8-week schedule and compressed 4-week plan
├── GLOSSARY.md         terms, one line each
├── REFERENCES.md       books, courses and what to use them for
├── topics/
│   ├── 01-logic-and-proof/
│   ├── 02-sets-relations-functions/
│   ├── 03-counting-and-combinatorics/
│   ├── 04-graph-theory/
│   ├── 05-number-theory/
│   ├── 06-recurrences/
│   └── 07-probability-and-information/
│       ├── README.md      what this topic covers and why it matters
│       ├── notes.md       definitions, results, worked examples
│       ├── exercises.md   practice problems
│       └── solutions.md   worked answers
└── code/               runnable Python (standard library only)
```

Each topic folder is self-contained: read its README for scope and time, then
`notes.md`, then `exercises.md`, and only then `solutions.md`.

## Topic → what it unlocks in AI/ML

| Topic | Main idea | Where it shows up |
|---|---|---|
| 01 Logic and proof | Truth, implication, induction | Rule-based systems, decision rules, correctness of algorithms and constraints |
| 02 Sets, relations, functions | Collections, mappings, equivalence | Tables and joins, feature-to-target mappings, deduplication and identity |
| 03 Counting and combinatorics | Counting without listing | Hypothesis-space sizes, parameter counts, sampling, hash collisions |
| 04 Graph theory | Vertices, edges, paths, trees | Networks, PageRank, graph neural networks, routing, scheduling |
| 05 Number theory | Divisibility, gcd, modular arithmetic | Hashing, cryptography, finite fields, pseudorandom generators |
| 06 Recurrences | Growth of recursive processes | Runtime analysis, dynamic programming, sequence models |
| 07 Probability and information | Uncertainty, evidence, surprise | Naive Bayes, Bayes classifiers, cross-entropy, information gain, MCMC |

The table is a map, not a claim that every topic is equally weighted in every
role. If you are building models rather than analysing them, topics 07 and 04
tend to pay off fastest. If you are doing systems, security or algorithms, 05
and 06 matter more.

## How to use this

1. Pick a topic and read its README for time and prerequisites.
2. Read `notes.md` with a pen. Redo every worked example on paper before moving on.
3. Do `exercises.md` without looking at solutions. Proof answers need to be
   written in full sentences.
4. Check `solutions.md` and, more importantly, compare your reasoning, not just
   your final number.
5. Run the matching `code/` script to see the idea compute.
6. Write three sentences in your own words about what the topic is for. If you
   cannot, re-read the ML connection section.

**Suggested order:** 01 → 02 → 03 → 04 → 05 → 06 → 07. You can start 07 earlier
if probability is your immediate goal, but 01–03 make the counting arguments in
07 much easier.

## Scope

**Included:** discrete mathematics as used in computer science and machine
learning: logic, proof, sets, relations, functions, counting, graphs, number
theory, recurrences, discrete probability and information.

**Not included:** linear algebra (vectors, matrices, eigenvalues), multivariable
calculus, optimisation theory, and statistical inference beyond the discrete
foundations. Those are required for a full ML mathematics base. This repo is the
discrete layer, not the whole foundation. Treat linear algebra and calculus as
the next two courses, and expect to return to them while studying models.

## Conventions

- ℕ means nonnegative integers unless stated otherwise; state the convention
  when it matters.
- Asymptotic notation describes growth, not exact counts.
- All code uses only the Python standard library so it runs anywhere.

## License

MIT. Use it, adapt it, teach with it. Add your name to the copyright if you
distribute a modified version.
