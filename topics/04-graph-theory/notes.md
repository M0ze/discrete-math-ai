# 04 — Graph Theory — notes


## 1. Basic definitions

A graph G = (V, E) has a set of vertices V and edges E ⊆ {{u, v} | u, v ∈ V, u ≠ v}
for a simple undirected graph. A directed graph (digraph) has ordered pairs.

- Degree: the number of edges incident to a vertex.
- Handshaking lemma: the sum of all degrees equals 2|E|. Hence the number of
  odd-degree vertices is even. (Each edge contributes 1 to the degree of each
  of its two endpoints.)
- A path is a sequence of vertices with consecutive ones adjacent. It is simple
  if no vertex repeats. A cycle is a path that starts and ends at the same vertex.
- Connected: every pair of vertices has a path between them.
- A tree is a connected graph with no cycles. A tree on n vertices has exactly
  n − 1 edges.

Example: K_n is the complete graph on n vertices, with C(n,2) edges. A tree on
6 vertices has 5 edges; a connected graph on 6 vertices needs at least 5 edges.

## 2. Searching a graph

Breadth-first search (BFS) explores neighbours in layers using a queue. It finds
shortest paths in an unweighted graph (fewest edges). Depth-first search (DFS)
uses a stack (or recursion) and goes deep first; it is good for connectivity,
cycle detection and topological ordering.

BFS from a source marks distances; the first time you reach a vertex is a
shortest-path distance in edges. That is why BFS is the default for "minimum
number of hops".

## 3. Spanning trees

A spanning tree of a connected graph is a tree containing every vertex. Every
connected graph has at least one. A minimum spanning tree minimises the sum of
edge weights (Kruskal or Prim). Applications: network design with minimal cost,
clustering (minimum spanning tree based), and approximation algorithms.

## 4. Euler and Hamiltonian

- An Eulerian circuit uses every edge exactly once. A connected graph has one
  iff every vertex has even degree (for the undirected case).
- A Hamiltonian cycle visits every vertex exactly once. Deciding whether one
  exists is hard in general; do not confuse the two. Eulerian is about edges,
  Hamiltonian about vertices.

## 5. Colouring and mapping

A proper colouring assigns colours so adjacent vertices differ. The chromatic
number is the minimum number of colours. Map colouring is the classic case.
Colouring appears in scheduling (time slots as colours, conflicts as edges) and
in register allocation.

## 6. Shortest paths and PageRank

Dijkstra's algorithm finds shortest paths from a source when edge weights are
non-negative, using a priority queue. It is the basis of many routing systems.

PageRank models a random surfer who follows links and occasionally jumps. A
page's score is high when many good pages link to it, computed as the stationary
distribution of the resulting Markov chain. This is a discrete-probability and
linear-algebra idea in disguise, and it shows how a graph can produce a ranking.

## 7. Where this shows up

Social networks (people as vertices, friendship as edges), citation networks,
recommendation graphs (users and items), molecule graphs, and the graph structure
inside decision trees. When you see "relationship" or "network", ask: what is a
vertex, what is an edge, and does direction matter?

