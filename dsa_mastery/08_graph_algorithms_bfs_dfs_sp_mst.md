# Guide 08: Graph Algorithms — BFS, DFS, Shortest Paths & Minimum Spanning Trees
**Covers: DSA-1 Module 5 & DSA-2 Module 5 (100% of Topics)**

---

## Part 1: Graph Traversal — BFS, DFS & Connected Components

Let `V` = number of vertices, `E` = number of edges. Using an **Adjacency List**, BFS and DFS run in **`O(V + E)` time** and **`O(V)` space** because every vertex enters the queue/stack at most once and every edge is inspected at most twice (undirected) or once (directed).

> **Golden Rule of Graph Traversal:** Unlike Trees (which never loop!), Graphs **CAN HAVE CYCLES**! Without a **`visited` set**, BFS/DFS would walk in circles forever!

### 1. Breadth-First Search (BFS — FIFO Queue)
Explores outward in layers: all nodes at distance `1`, then distance `2`, then distance `3`...
**Superpower:** In an **unweighted** graph (all edge weights = 1), the **very first time BFS reaches `target`** is GUARANTEED to be the **shortest path**!

```python
from collections import deque

def bfs(adj, start):
    visited = {start}               # Mark visited BEFORE enqueueing (just like Flood Fill!)
    queue = deque([start])
    order = []

    while queue:
        u = queue.popleft()
        order.append(u)
        for v in adj[u]:
            if v not in visited:
                visited.add(v)
                queue.append(v)
    return order
```

### 2. Depth-First Search (DFS — Recursion & Explicit Stack)
Plunges as deep as possible down one path before backtracking!
**Superpowers:** Cycle detection, topological sorting, finding connected components, maze solving.

```python
# Version A: Recursive DFS (watch recursion limit on huge graphs!)
def dfs_recursive(adj, start, visited=None, order=None):
    if visited is None:
        visited = set()
        order = []
    visited.add(start)
    order.append(start)
    for v in adj[start]:
        if v not in visited:
            dfs_recursive(adj, v, visited, order)
    return order

# Version B: Iterative DFS (Stack — safe for huge graphs!)
def dfs_iterative(adj, start):
    visited = set()
    stack = [start]
    order = []
    while stack:
        u = stack.pop()
        if u in visited:
            continue
        visited.add(u)
        order.append(u)
        for v in reversed(adj[u]):  # Reversed preserves left-to-right order like recursion
            if v not in visited:
                stack.append(v)
    return order
```

### 3. Finding Connected Components (`O(V + E)`)
Suppose an undirected graph has **3 disconnected islands**: `{0,1,2}`, `{3,4}`, `{5}`. Starting BFS from `0` only finds `{0,1,2}`!
To find **ALL** islands (Connected Components): loop over every vertex `0..V-1`; whenever you spot an unvisited vertex, start a new BFS/DFS to collect its whole island!
```python
def find_connected_components(adj, V):
    visited = set()
    components = []

    for start in range(V):
        if start not in visited:
            comp = []
            queue = deque([start])
            visited.add(start)
            while queue:
                u = queue.popleft()
                comp.append(u)
                for v in adj[u]:
                    if v not in visited:
                        visited.add(v)
                        queue.append(v)
            components.append(comp)
    return components
```
*(In Case Study No. 124, Flood Fill finds the **single connected component** starting at `(start_row, start_col)`!)*

---

## Part 2: Shortest Path Algorithms (Weighted Graphs)

### What Is "Edge Relaxation"? (The 1 Idea Behind BOTH Dijkstra & Bellman-Ford)
Suppose you currently know a route from `Start -> v` costing `dist[v] = 10` hours.
Now you look at a road `u -> v` of length `w = 3`, and you know `Start -> u` takes `dist[u] = 4` hours.
Walking `Start -> u -> v` takes `4 + 3 = 7 < 10`! So we **relax (improve)** `dist[v] = 7`!
```python
if dist[u] + w < dist[v]:
    dist[v] = dist[u] + w
```

---

### 1. Dijkstra's Algorithm (Greedy + Min-Heap Priority Queue)
- **Use when:** All edge weights are **NON-NEGATIVE (`w >= 0`)**.
- **Time:** **`O((V + E) log V)`** | **Space:** `O(V + E)`.
- **How it works:**
  1. Set `dist[start] = 0`, all other `dist[v] = inf`. Push `(0, start)` into a Min-Heap `pq`.
  2. Pop the vertex `u` with the **smallest known distance `d`**.
  3. **Stale Check:** If `d > dist[u]`, an even shorter path to `u` was already popped earlier -> `continue`!
  4. Relax every outgoing edge `(u -> v, w)`: if `dist[u] + w < dist[v]`, update `dist[v]` and push `(dist[v], v)`.

**Step-by-Step Dry Run** (`Start = 0`, Edges: `0->1 (4)`, `0->2 (1)`, `2->1 (2)`, `1->3 (1)`, `2->3 (5)`):
1. Init: `dist = [0, inf, inf, inf]`, `pq = [(0, 0)]`
2. Pop `(0, 0)`: relax `1` (`0+4=4`), relax `2` (`0+1=1`). `dist = [0, 4, 1, inf]`, `pq = [(1, 2), (4, 1)]`
3. Pop `(1, 2)` (**smallest!**): relax `1` (`1+2=3 < 4` -> updates `dist[1]=3`!), relax `3` (`1+5=6`). `dist = [0, 3, 1, 6]`, `pq = [(3, 1), (4, 1), (6, 3)]`
4. Pop `(3, 1)`: relax `3` (`3+1=4 < 6` -> updates `dist[3]=4`!). `dist = [0, 3, 1, 4]`
5. Pop `(4, 1)`: `4 > dist[1](3)` -> **stale, skip!**
6. Pop `(4, 3)`: done! Shortest distances from `0`: **`[0, 3, 1, 4]`**.

```python
import heapq

def dijkstra(adj, V, start):
    dist = [float("inf")] * V
    dist[start] = 0
    pq = [(0, start)]  # (current_distance, vertex)

    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue   # Ignore outdated heap entry
        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(pq, (dist[v], v))
    return dist
```

#### Why Does Dijkstra FAIL on Negative Edge Weights? (Exact Counterexample!)
Draw this tiny 3-node graph:
- `0 -> 1` weight **`5`**
- `0 -> 2` weight **`2`**
- `1 -> 2` weight **`-10`**
Dijkstra pops `(2, 2)` first and **locks `dist[2] = 2`** as final! Later it pops `(5, 1)` and sees `5 + (-10) = -5`, violating its greedy rule that distances only increase! *(In standard Dijkstra with a `visited` set, `2` would NEVER even update to `-5`!)*

---

### 2. Bellman-Ford Algorithm (DP — Handles Negative Weights & Detects Negative Cycles!)
- **Use when:** Graph has **negative edge weights**, OR you must detect a **Negative Weight Cycle** (a loop whose edges sum to `< 0`, letting you loop forever to get `-infinity` cost!).
- **Time:** **`O(V * E)`** | **Space:** `O(V)`.
- **Why `V - 1` iterations?** Any shortest path without cycles has at most **`V - 1` edges**! Pass 1 locks in shortest paths of `<= 1` edge; Pass 2 locks `<= 2` edges; ... Pass `V - 1` guarantees ALL true shortest paths are found!
- **Negative Cycle Check (`V`-th pass):** After `V - 1` passes, run ONE MORE pass over all edges. If ANY edge STILL relaxes (`dist[u] + w < dist[v]`), a **Negative Weight Cycle** MUST exist!

```python
def bellman_ford(edges, V, start):
    # edges is a list of (u, v, weight)
    dist = [float("inf")] * V
    dist[start] = 0

    # Relax ALL edges V - 1 times
    for _ in range(V - 1):
        updated = False
        for u, v, w in edges:
            if dist[u] != float("inf") and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                updated = True
        if not updated:
            break  # Early stop optimization if nothing changed!

    # V-th pass: check for negative weight cycles
    for u, v, w in edges:
        if dist[u] != float("inf") and dist[u] + w < dist[v]:
            return None, True   # Negative weight cycle detected!

    return dist, False
```

### Shortest Path Algorithms Comparison Table
| Algorithm | Weights Allowed | Time Complexity | Space | Detects Neg Cycle? | Strategy |
|---|---|---|---|---|---|
| **BFS** | Unweighted (`w = 1`) | **`O(V + E)`** | `O(V)` | N/A | Queue (FIFO) |
| **Dijkstra** | Non-negative (`w >= 0`) | **`O((V + E) log V)`** | `O(V + E)` | **No (Fails!)** | Greedy + Min-Heap |
| **Bellman-Ford** | Any (incl. negative!) | `O(V * E)` | `O(V)` | **Yes (`V`-th pass)** | DP / `V-1` Relaxations |

---

## Part 3: Minimum Spanning Tree (MST) — Kruskal's & Prim's

### What Is an MST? (Everyday Analogy)
Suppose 5 villages (`V = 5`) need fiber-optic internet cables. You only need every village connected to the network (not direct roads between every pair!) at the **minimum total cable cost**:
- An **MST** of a connected, undirected, weighted graph picks **exactly `V - 1` edges** that connect **all `V` vertices** with **zero cycles** and **minimum total weight**!

---

### 1. Kruskal's Algorithm (Edge-Centric Greedy + Union-Find)
**Idea:**
1. Sort ALL edges from cheapest to most expensive (`O(E log E)`).
2. Walk through sorted edges one by one:
   - Do endpoints `u` and `v` belong to DIFFERENT groups right now?
     - **YES:** Add `(u, v, w)` to MST and **merge (Union)** their groups!
     - **NO (`find(u) == find(v)`):** Adding `(u, v)` would create a **cycle** -> skip it!
3. Stop as soon as **`V - 1` edges** are picked!

#### How Union-Find (Disjoint Set Union) Works in `~O(1)` Per Op!
- **`parent[x]`:** Every group has one leader (`parent[leader] == leader`).
- **Path Compression (`find`):** When walking up to find `x`'s leader, point `x` directly to the leader so future lookups are instant!
- **Union by Rank:** Always attach the **shorter** tree under the **taller** tree so depth stays flat!

```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Path compression!
        return self.parent[x]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False   # Already in same set -> adding edge creates a cycle!
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True

def kruskal_mst(edges, V):
    # edges = [(u, v, w), ...]
    sorted_edges = sorted(edges, key=lambda e: e[2])
    uf = UnionFind(V)
    mst_cost = 0
    mst_edges = []

    for u, v, w in sorted_edges:
        if uf.union(u, v):
            mst_cost += w
            mst_edges.append((u, v, w))
            if len(mst_edges) == V - 1:
                break
    return mst_cost, mst_edges
```
- **Time:** **`O(E log E)`** (dominated by sorting edges). Best for **sparse graphs**.

---

### 2. Prim's Algorithm (Vertex-Centric Greedy + Min-Heap)
**Idea (Notice how similar to Dijkstra this looks!):**
1. Start at vertex `0` (put `(0, 0, -1)` = `(weight, node, parent)` in Min-Heap `pq`).
2. Pop the cheapest edge `(w, u, parent)` leading to an **unvisited** vertex `u`.
3. Mark `u` visited, add `w` to `mst_cost`, and push all edges `(edge_w, v, u)` to unvisited neighbors `v`!
4. Stop once all `V` vertices are visited!

```python
import heapq

def prim_mst(adj, V, start=0):
    visited = set()
    pq = [(0, start, -1)]   # (edge_weight, vertex, parent)
    mst_cost = 0
    mst_edges = []

    while pq and len(visited) < V:
        w, u, parent = heapq.heappop(pq)
        if u in visited:
            continue
        visited.add(u)
        mst_cost += w
        if parent != -1:
            mst_edges.append((parent, u, w))
        for v, edge_w in adj[u]:
            if v not in visited:
                heapq.heappush(pq, (edge_w, v, u))
    return mst_cost, mst_edges
```
- **Time:** **`O((V + E) log V)`**. Best for **dense graphs**!

---

### Kruskal vs. Prim Comparison + Shortest Path vs. MST Trap!

| Feature | Kruskal's MST | Prim's MST |
|---|---|---|
| **Approach** | Picks cheapest **edges** globally | Grows **1 connected tree** from a start vertex |
| **Helper Data Structure** | **Union-Find** + Sorting | **Min-Heap Priority Queue** |
| **Time Complexity** | `O(E log E)` | `O((V + E) log V)` |
| **Works on Disconnected Graphs?** | Produces a Minimum Spanning **Forest** | Only spans the start node's component |
| **Best For** | **Sparse** graphs | **Dense** graphs |

#### Classic Viva Trap: Is Dijkstra's Shortest Path Tree Always an MST? **NO!**
Look at a triangle with `Start = A`:
- `A --(5)-- B`, `A --(5)-- C`, `B --(2)-- C`
- **Dijkstra from `A`:** Picks `A->B (5)` and `A->C (5)` -> total weight **`10`** (minimizes distance from `A` to each node!).
- **MST (Kruskal/Prim):** Picks `B-C (2)` and `A-B (5)` -> total weight **`7`** (now `A->C` takes `5+2=7`, NOT shortest from `A`, yet total wire cost is lower!).

---

## Viva Quick-Fire Questions (DSA-1 Mod 5 & DSA-2 Mod 5)
1. **Q:** *Why do both BFS and DFS take `O(V + E)` on an Adjacency List?*  
   **A:** Every vertex is popped/visited once (`O(V)`), and we iterate over each vertex's adjacency list once (`sum of degrees = 2E` undirected or `E` directed -> `O(E)`).
2. **Q:** *Dijkstra vs Bellman-Ford — when do you MUST use Bellman-Ford?*  
   **A:** Whenever edges can have **negative weights** or when you need to detect a **negative weight cycle**.
3. **Q:** *In Kruskal's algorithm, what data structure detects cycles in almost `O(1)` time?*  
   **A:** **Union-Find (Disjoint Set Union)** with Path Compression and Union by Rank (`O(alpha(V))` inverse Ackermann time per operation).
4. **Q:** *Can an MST have `V` edges?*  
   **A:** No! Connecting `V` vertices with `V` edges guarantees at least one cycle, violating the definition of a Tree (`V - 1` edges).
