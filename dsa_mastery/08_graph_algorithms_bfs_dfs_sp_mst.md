# Guide 08: Graph Algorithms — BFS, DFS, Shortest Paths & Minimum Spanning Trees
**Covers: DSA-1 Module 5 & DSA-2 Module 5**

---

## 1. Graph Traversal: BFS, DFS & Connected Components
Let `V` = number of vertices, `E` = number of edges. Both run in **`O(V + E)`** time and **`O(V)`** space using an Adjacency List!

### A. Breadth-First Search (BFS — Queue)
Explores level-by-level. **Guarantees shortest path (minimum edges) in unweighted graphs!**
```python
from collections import deque

def bfs(adj, start):
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in adj[node]:
            if nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)
    return order
```

### B. Depth-First Search (DFS — Stack / Recursion)
Explores deep along each branch before backtracking. Great for cycle detection, topological sort, and maze solving.
```python
def dfs_iterative(adj, start):
    visited = set()
    stack = [start]
    order = []
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for nxt in adj[node]:
            if nxt not in visited:
                stack.append(nxt)
    return order
```

### C. Count Connected Components in an Undirected Graph (`O(V + E)`)
Loop through all vertices `0..V-1`; whenever an unvisited vertex is found, run BFS/DFS to mark its entire island and increment `components += 1`. *(Flood Fill is literally finding ONE connected component on a 2D grid graph!)*

---

## 2. Shortest Path Algorithms

### A. Dijkstra's Algorithm (Greedy + Min-Heap)
- **Use when:** All edge weights are **NON-NEGATIVE (`w >= 0`)**.
- **Time:** **`O((V + E) log V)`** using `heapq`.
- **Idea:** Always pop the unvisited node with the smallest known distance `dist[u]`, and **relax** its neighbors: if `dist[u] + w < dist[v]`, update `dist[v]` and push `(dist[v], v)`.
```python
import heapq

def dijkstra(adj, start, V):
    dist = [float("inf")] * V
    dist[start] = 0
    pq = [(0, start)]  # (distance, node)

    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue  # Stale entry
        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(pq, (dist[v], v))
    return dist
```

### B. Bellman-Ford Algorithm (Dynamic Programming / Edge Relaxation)
- **Use when:** Edges **can be NEGATIVE**, or you need to **detect negative weight cycles**!
- **Time:** **`O(V * E)`** (slower than Dijkstra, but handles negative weights!).
- **Idea:** Relax ALL `E` edges `V - 1` times. Then run **1 extra (`V`-th) pass**: if any edge STILL improves (`dist[u] + w < dist[v]`), a **Negative Weight Cycle** exists!
```python
def bellman_ford(edges, V, start):
    dist = [float("inf")] * V
    dist[start] = 0

    for _ in range(V - 1):
        for u, v, w in edges:
            if dist[u] != float("inf") and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    # V-th pass: check for negative weight cycle
    for u, v, w in edges:
        if dist[u] != float("inf") and dist[u] + w < dist[v]:
            return None, True  # Negative cycle detected!
    return dist, False
```

### Dijkstra vs. Bellman-Ford (Viva Comparison)
| Feature | Dijkstra | Bellman-Ford |
|---|---|---|
| Strategy | Greedy (Min-Heap) | DP / Relax all edges `V-1` times |
| Time Complexity | `O((V + E) log V)` | `O(V * E)` |
| Negative Weights? | **Fails!** | **Works!** |
| Negative Cycle Detection? | No | **Yes** (`V`-th pass) |

---

## 3. Minimum Spanning Tree (MST)
Given a connected, undirected, weighted graph, an **MST** connects ALL `V` vertices using **`V - 1` edges** with **no cycles** and the **minimum possible total edge weight**.

### A. Kruskal's Algorithm (Edge-Centric Greedy + Union-Find)
- **Time:** **`O(E log E)`** (sorting edges dominates).
- **Best for:** **Sparse graphs**.
- **Steps:** Sort all edges by weight ascending; add each edge `(u, v, w)` if `u` and `v` belong to different components (checked via **Disjoint Set / Union-Find** so no cycle is formed!), until `V - 1` edges are chosen.
```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Path compression
        return self.parent[x]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False  # Already connected -> would form a cycle!
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True

def kruskal_mst(edges, V):
    edges_sorted = sorted(edges, key=lambda e: e[2])  # (u, v, w)
    uf = UnionFind(V)
    mst_cost, mst_edges = 0, []
    for u, v, w in edges_sorted:
        if uf.union(u, v):
            mst_cost += w
            mst_edges.append((u, v, w))
            if len(mst_edges) == V - 1:
                break
    return mst_cost, mst_edges
```

### B. Prim's Algorithm (Vertex-Centric Greedy + Min-Heap)
- **Time:** **`O((V + E) log V)`**.
- **Best for:** **Dense graphs** (grows one tree outward from a starting node).
```python
def prim_mst(adj, V, start=0):
    visited = set()
    pq = [(0, start)]  # (edge_weight, node)
    mst_cost = 0
    while pq and len(visited) < V:
        w, u = heapq.heappop(pq)
        if u in visited:
            continue
        visited.add(u)
        mst_cost += w
        for v, edge_w in adj[u]:
            if v not in visited:
                heapq.heappush(pq, (edge_w, v))
    return mst_cost
```

### Kruskal vs. Prim (Viva Comparison)
- **Kruskal:** Sorts edges globally, uses **Union-Find**, may maintain multiple forests before merging, better for **sparse** graphs.
- **Prim:** Grows a **single tree** from a root using a **Min-Heap**, mirrors Dijkstra's structure, better for **dense** graphs.

---

## Viva Quick-Fire Questions
1. **Q:** *Why does Dijkstra fail with negative edge weights?*  
   **A:** Once Dijkstra pops a vertex `u`, it greedily assumes `dist[u]` is final. A later negative edge could create a shorter path to `u`, violating that assumption.
2. **Q:** *What is the difference between Shortest Path Tree (Dijkstra) and MST (Prim/Kruskal)?*  
   **A:** Dijkstra minimizes distance from **one source to each node**; MST minimizes the **sum of all edge weights** connecting the entire graph.
