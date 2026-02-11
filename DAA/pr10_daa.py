from collections import deque

def bfs_shortest_path(graph, src, n):
    visited = [False] * n
    distance = [-1] * n   # -1 means unreachable

    # BFS queue
    queue = deque([src])
    visited[src] = True
    distance[src] = 0

    while queue:
        u = queue.popleft()

        for v in graph[u]:
            if not visited[v]:
                visited[v] = True
                distance[v] = distance[u] + 1
                queue.append(v)

    return distance

# Driver Code
if __name__ == "__main__":
    # Example undirected graph (Adjacency List)
    n = 6
    graph = [[] for _ in range(n)]

    # Adding edges (undirected)
    edges = [(0, 1), (0, 2), (1, 3), (2, 4), (3, 4), (3, 5)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    src = 0
    distances = bfs_shortest_path(graph, src, n)

    print(f"Shortest distance from vertex {src} to all vertices:")
    for i, d in enumerate(distances):
        print(f"Vertex {i} : {d}")