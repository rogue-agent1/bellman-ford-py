"""Bellman-Ford — shortest paths with negative edges."""
def bellman_ford(edges, n, src):
    dist = [float('inf')] * n
    dist[src] = 0
    for _ in range(n - 1):
        for u, v, w in edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    # Negative cycle check
    for u, v, w in edges:
        if dist[u] != float('inf') and dist[u] + w < dist[v]:
            return None  # negative cycle
    return dist

if __name__ == "__main__":
    edges = [(0,1,4), (0,2,1), (2,1,2), (1,3,1), (2,3,5)]
    dist = bellman_ford(edges, 4, 0)
    print(f"Distances: {dist}")
    assert dist == [0, 3, 1, 4]
    neg = [(0,1,1), (1,2,-1), (2,0,-1)]
    assert bellman_ford(neg, 3, 0) is None
    print("All tests passed!")
