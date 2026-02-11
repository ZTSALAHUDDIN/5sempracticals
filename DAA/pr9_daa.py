def bellman_ford(vertices, edges, src):
    # Step 1: Initialize distances
    dist = [float('inf')] * vertices
    dist[src] = 0

    # Step 2: Relax edges |V| - 1 times
    for _ in range(vertices - 1):
        for u, v, w in edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    # Step 3: Check for negative weight cycles
    for u, v, w in edges:
        if dist[u] != float('inf') and dist[u] + w < dist[v]:
            print("Graph contains negative weight cycle")
            return None

    return dist

# Driver Code
if __name__ == "__main__":
    # Graph represented as edge list (u, v, weight)
    vertices = 5
    edges = [
        (0, 1, -1),
        (0, 2, 4),
        (1, 2, 3),
        (1, 3, 2),
        (1, 4, 2),
        (3, 2, 5),
        (3, 1, 1),
        (4, 3, -3)
    ]

    src = 0
    distances = bellman_ford(vertices, edges, src)

    if distances:
        print(f"Shortest distances from vertex {src}:")
        for i, d in enumerate(distances):
            print(f"Vertex {i} : {d}")