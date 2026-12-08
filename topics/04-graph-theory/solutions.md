# 04 — Graph Theory — solutions

Worked answers. Check your reasoning against these, not just the final number.


1. Sum of degrees = 2·3 + 1·(n−3) = 6 + (n−3). This must be even. If n is even,
   6 + (n−3) is odd; if n is odd, it is even — so parity alone does not rule it
   out. The correct obstruction is different: a graph with three degree-2 vertices
   and the rest degree 1 has an odd number of odd-degree vertices (n−3), which
   must be even by handshaking. So choose n odd to get a contradiction, or simply
   note that the number of odd-degree vertices must be even. State the parity
   argument: odd-degree vertices come in pairs.

2. K_5 has C(5,2) = 10 edges. A tree on 5 vertices has 4 edges.

3. A finite tree with n ≥ 2 has at least two leaves. Proof by considering a
   longest path: its endpoints cannot be adjacent to any vertex outside the path
   (else the path could be extended) and cannot have degree > 1 inside the path
   (else a cycle), so each endpoint has degree 1.

4. Eulerian circuit: every vertex even degree, e.g. a triangle or a cycle.
   Eulerian path but not circuit: exactly two vertices of odd degree, e.g. a path
   graph with 3 vertices (degrees 1, 2, 1). The condition: connected and all even
   for a circuit; connected and exactly two odd for a path.

5. A Hamiltonian cycle visits every vertex once. High connectivity can still fail:
   two complete subgraphs joined by a single cut vertex has high local degree but
   no Hamiltonian cycle if the cut vertex would have to be visited twice. The
   point is that degree conditions are necessary but not sufficient.

6. Example: square A–B–C–D–A with a diagonal A–C. BFS from A gives distances
   A=0, B=1, C=1, D=1. DFS order depends on neighbour order, e.g. A, B, C, D.
   BFS gives layer-by-layer shortest distances; DFS gives a deep path first.

7. Minimum for connected: 7 (a tree). Maximum simple: C(8,2) = 28.

8. Example graph: A–B weight 1, B–C weight 2, A–C weight 4, C–D weight 1.
   From A: A=0, B=1, C=3 (via B), D=4 (via C). The direct A–C edge is longer.

9. Jobs are vertices; an edge means the two jobs cannot run at the same time. A
   proper colouring assigns a colour (time slot) so adjacent jobs differ. The
   chromatic number is the minimum number of slots.

10. PageRank follows links and treats a random jump with some probability, so the
    scores converge to a stationary distribution. A dead end with no outgoing
    links traps the random walk; the jump term (or a tie-breaking rule) fixes it.

