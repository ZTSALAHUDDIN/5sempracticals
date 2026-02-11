import sys

# Function to find vertex with minimum distance not in SPTSet
def min_distance(dist, sptSet, n):
    min_val = sys.maxsize
    min_index = -1
    for v in range(n):
        if not sptSet[v] and dist[v] < min_val:
            min_val = dist[v]
            min_index = v
    return min_index

# Dijkstra's Algorithm (SPTSet)
def dijkstra(graph, src, n):
    dist = [sys.maxsize] * n
    dist[src] = 0
    sptSet = [False] * n

    for _ in range(n):
        # Step 1: Pick vertex with min distance not in sptSet
        u = min_distance(dist, sptSet, n)
        sptSet[u] = True

        # Step 2: Update distance of neighbors of u
        for v in range(n):
            if (graph[u][v] > 0 and not sptSet[v] and
                dist[u] + graph[u][v] < dist[v]):
                dist[v] = dist[u] + graph[u][v]

    return dist

# Driver Code
if __name__ == "__main__":
    # Example graph as adjacency matrix (5 vertices)
    graph = [
        [0, 10, 0, 5, 0],
        [0, 0, 1, 2, 0],
        [0, 0, 0, 0, 4],
        [0, 3, 9, 0, 2],
        [7, 0, 6, 0, 0]
    ]

    n = len(graph)
    src = 0
    distances = dijkstra(graph, src, n)

    print(f"Shortest distances from vertex {src}:")
    for i, d in enumerate(distances):
        print(f"Vertex {i} : {d}")
