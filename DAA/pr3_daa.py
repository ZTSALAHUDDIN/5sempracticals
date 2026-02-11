class DisjointSet:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)

        if rootX == rootY:
            return False  # cycle

        if self.rank[rootX] < self.rank[rootY]:
            self.parent[rootX] = rootY
        elif self.rank[rootX] > self.rank[rootY]:
            self.parent[rootY] = rootX
        else:
            self.parent[rootY] = rootX
            self.rank[rootX] += 1
        return True

# Kruskal's Algorithm
def kruskal(n, edges):
    dsu = DisjointSet(n)
    mst_cost = 0
    mst_edges = []

    # Step 1: Sort edges by weight
    edges.sort()

    # Step 2: Pick edges one by one
    for w, u, v in edges:
        if dsu.union(u, v):
            mst_cost += w
            mst_edges.append((u, v, w))

    return mst_cost, mst_edges

if __name__ == "__main__":
    # Example Graph (undirected)
    n = 4 
    edges = [
        (10, 0, 1),
        (16, 0, 2),
        (5, 0, 3),
        (1, 1, 2),
        (4, 2, 3)
    ]

    cost, mst = kruskal(n, edges)
    print("Edges in MST:")
    for u, v, w in mst:
        print(f"{u} -- {v} == {w}")
    print("Total cost of MST:", cost)