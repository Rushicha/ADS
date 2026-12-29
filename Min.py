import heapq

# Weighted undirected graph: (weight, u, v)
EDGES = [
    (7, "A", "B"), (5, "A", "D"), (8, "B", "C"), (9, "B", "D"),
    (7, "B", "E"), (5, "C", "E"), (15, "D", "E"), (6, "D", "F"),
    (8, "E", "F"), (9, "E", "G"), (11, "F", "G"),
]
VERTICES = ["A", "B", "C", "D", "E", "F", "G"]


# ---------------- Union-Find (Disjoint Set) ----------------
class DisjointSet:
    def __init__(self, items):
        self.parent = {x: x for x in items}
        self.rank = {x: 0 for x in items}

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])   # path compression
        return self.parent[x]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False                                  # same set -> cycle
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra                              # union by rank
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


# ---------------- Kruskal's algorithm ----------------
def kruskal(vertices, edges):
    ds = DisjointSet(vertices)
    mst, total = [], 0
    print("Kruskal's algorithm (edges in increasing order of weight):")
    for w, u, v in sorted(edges):
        if ds.union(u, v):
            mst.append((u, v, w))
            total += w
            print(f"  {u}-{v} ({w})  -> ACCEPTED")
        else:
            print(f"  {u}-{v} ({w})  -> rejected (would form a cycle)")
        if len(mst) == len(vertices) - 1:
            break
    return mst, total


# ---------------- Prim's algorithm ----------------
def prim(vertices, edges, start):
    adj = {v: [] for v in vertices}
    for w, u, v in edges:
        adj[u].append((w, u, v))
        adj[v].append((w, v, u))
    visited = {start}
    heap = list(adj[start])
    heapq.heapify(heap)
    mst, total = [], 0
    print(f"Prim's algorithm (starting from {start}):")
    while heap and len(visited) < len(vertices):
        w, u, v = heapq.heappop(heap)
        if v in visited:
            continue
        visited.add(v)
        mst.append((u, v, w))
        total += w
        print(f"  add {u}-{v} ({w})")
        for edge in adj[v]:
            if edge[2] not in visited:
                heapq.heappush(heap, edge)
    return mst, total


if __name__ == "__main__":
    print("Graph edges (u-v : weight):")
    for w, u, v in sorted(EDGES, key=lambda e: (e[1], e[2])):
        print(f"  {u}-{v} : {w}")
    print()

    k_edges, k_total = kruskal(VERTICES, EDGES)
    print("\nKruskal MST edges:", [(u, v, w) for u, v, w in k_edges])
    print("Kruskal total weight:", k_total)
    print()

    p_edges, p_total = prim(VERTICES, EDGES, "A")
    print("\nPrim MST edges:", [(u, v, w) for u, v, w in p_edges])
    print("Prim total weight:", p_total)

    print("\nBoth algorithms give the same total weight:", k_total == p_total)