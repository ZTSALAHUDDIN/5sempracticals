import heapq
# Prim's Algorithm
def prim(n, graph):
   
    visited = [False] * n
    min_heap = [(0, 0)]  # (weight, vertex), start from vertex 0
    mst_cost = 0
    mst_edges = []

    while min_heap:
        w, u = heapq.heappop(min_heap)
        if visited[u]:
            continue
        
        visited[u] = True
        mst_cost += w

        if w != 0: 
            mst_edges.append((parent[u], u, w))

        for v, weight in graph[u]:
            if not visited[v]:
                parent[v] = u
                heapq.heappush(min_heap, (weight, v))

    return mst_cost, mst_edges

if __name__ == "__main__":
    n = 4  

    graph = {
        0: [(1, 10), (2, 6), (3, 5)],
        1: [(0, 10), (3, 15)],
        2: [(0, 6), (3, 4)],
        3: [(0, 5), (1, 15), (2, 4)]
    }

    parent = [-1] * n  # to keep track of MST edges
    cost, mst = prim(n, graph)

    print("Edges in MST:")
    for u, v, w in mst:
        print(f"{u} -- {v} == {w}")
    print("Total cost of MST:", cost)