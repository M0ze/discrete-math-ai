"""BFS distances, the handshaking lemma and a tree edge-count check. Standard library only."""
from collections import deque


def bfs_distances(graph, source):
    """graph: dict vertex -> list of neighbours. Returns {vertex: distance}."""
    distances = {source: 0}
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if v not in distances:
                distances[v] = distances[u] + 1
                queue.append(v)
    return distances


def handshaking_ok(degree_counts):
    """Sum of degrees must equal 2 * number_of_edges."""
    total = sum(degree_counts.values())
    return total % 2 == 0, total


def is_tree(num_vertices, edges):
    """A simple graph is a tree iff it is connected and has n-1 edges."""
    if len(edges) != num_vertices - 1:
        return False
    adjacency = {v: [] for v in range(num_vertices)}
    for u, v in edges:
        adjacency[u].append(v)
        adjacency[v].append(u)
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for v in adjacency[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == num_vertices


def main():
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D"],
        "C": ["A", "D", "E"],
        "D": ["B", "C"],
        "E": ["C"],
    }
    print("BFS distances from A:", bfs_distances(graph, "A"))

    degrees = {v: len(neighbours) for v, neighbours in graph.items()}
    print("degree counts:", degrees)
    print("handshaking check (even sum):", handshaking_ok(degrees))

    print("\ntree checks (5 vertices):")
    print("  path 0-1-2-3-4:", is_tree(5, [(0, 1), (1, 2), (2, 3), (3, 4)]))
    print("  cycle 0-1-2-0:", is_tree(3, [(0, 1), (1, 2), (2, 0)]))
    print("  disconnected:", is_tree(4, [(0, 1), (2, 3)]))


if __name__ == "__main__":
    main()
