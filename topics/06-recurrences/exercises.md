# 06 — Recurrences and Algorithmic Analysis — exercises

Try these before looking at solutions. Show the steps, especially the algebra.


1. Solve T(n) = T(n−1) + 3, T(0) = 2, by unrolling.
2. Solve a(n) = 4a(n−1), a(0) = 1, and say what it grows like.
3. Solve the Fibonacci recurrence's characteristic equation and identify the
   larger root. (You do not need the full closed form.)
4. Merge sort has T(n) = 2T(n/2) + n. Show by unrolling that T(n) = Θ(n log n).
5. Binary search has T(n) = T(n/2) + 1. Solve it and explain in one sentence why
   adding elements only helps logarithmically.
6. Explain the difference between memoisation and tabulation. Give one example
   where each is natural.
7. The naive Fibonacci recursion recomputes values. Count approximately how many
   times F(3) is used when computing F(6) naïvely, and explain the fix.
8. A recurrence is T(n) = 3T(n/2) + n². Which term dominates? Use the Master
   theorem idea to justify your answer.
9. Why can a recurrence be wrong if the base case is outside the domain of n?
10. In two sentences, explain how dynamic programming changes the cost of a
    problem with overlapping subproblems.

