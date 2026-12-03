# Guide 07: Hashing & Graph Representations
**Covers: DSA-1 Module 5 (Basics) & DSA-2 Module 4**

---

## Part A: Hashing & Collision Handling

### 1. What Is Hashing?
A **Hash Table** stores `(key, value)` pairs in an array (buckets) of size `M`, using a **Hash Function** `h(key) -> index in 0..M-1` so lookup, insert, and delete take **`O(1)` average time** (`O(n)` worst case if everything collides).
- Common Hash Functions:
  - **Division Method:** `h(k) = k % M` (choose `M` as a prime number!).
  - **Multiplication / Polynomial Rolling Hash** (for strings).
- **Load Factor (`alpha`):** `alpha = N / M` (items / table size). When `alpha` gets too high (e.g., `> 0.75`), **rehash** into a `2x` larger table.

### 2. Collision Handling Techniques (When `h(k1) == h(k2)`)

#### A. Separate Chaining (Open Hashing)
Each bucket stores a **linked list** (or Python list) of colliding `(key, val)` pairs.
```python
class HashTableChaining:
    def __init__(self, size=11):
        self.size = size
        self.buckets = [[] for _ in range(size)]

    def _hash(self, key):
        return hash(key) % self.size

    def put(self, key, val):
        idx = self._hash(key)
        for i, (k, _) in enumerate(self.buckets[idx]):
            if k == key:
                self.buckets[idx][i] = (key, val)
                return
        self.buckets[idx].append((key, val))

    def get(self, key):
        idx = self._hash(key)
        for k, v in self.buckets[idx]:
            if k == key:
                return v
        return None
```

#### B. Open Addressing (Closed Hashing — All Items Live in the Array!)
- **Linear Probing:** Try `idx`, `(idx + 1) % M`, `(idx + 2) % M`, ...
  - *Disadvantage:* **Primary Clustering** (long contiguous filled blocks slow down searches).
- **Quadratic Probing:** Try `(idx + i^2) % M` for `i = 0, 1, 2, ...`
  - Reduces primary clustering, though still has *secondary clustering* if two keys share the same initial hash.
```python
class HashTableLinearProbing:
    def __init__(self, size=11):
        self.size = size
        self.keys = [None] * size
        self.vals = [None] * size

    def put(self, key, val):
        idx = hash(key) % self.size
        while self.keys[idx] is not None and self.keys[idx] != key:
            idx = (idx + 1) % self.size
        self.keys[idx] = key
        self.vals[idx] = val

    def get(self, key):
        idx = hash(key) % self.size
        start = idx
        while self.keys[idx] is not None:
            if self.keys[idx] == key:
                return self.vals[idx]
            idx = (idx + 1) % self.size
            if idx == start:
                break
        return None
```
**Comparison:** Chaining handles `alpha > 1` gracefully and deletes easily; Linear Probing uses no pointers and has better CPU cache locality when `alpha < 0.7`.

---

## Part B: Graph Representations

A Graph `G = (V, E)` consists of **Vertices (`V`)** and **Edges (`E`)**:
- **Undirected Graph:** Edge `(u, v)` goes both ways (`u <-> v`).
- **Directed Graph (Digraph):** Edge `u -> v` is one-way.
- **Weighted Graph:** Each edge carries a cost/weight `w`.

### 1. Adjacency Matrix (`V x V` 2D array)
`matrix[u][v] = 1` (or weight `w`, or `0`/`inf` if no edge).
- **Space:** **`O(V^2)`**
- **Check if edge `(u, v)` exists:** **`O(1)`**
- **Iterate all neighbors of `u`:** **`O(V)`**
- **Best for:** **Dense graphs** (`E` close to `V^2`) or tiny `V`.
- *(Fun connection: Our 2D Flood Fill `grid` is an implicit **grid graph** where each cell `(r, c)` has at most 4 or 8 neighbors—so we don't even need to build a `V x V` matrix!)*

### 2. Adjacency List (Dictionary / List of Lists)
Each vertex `u` stores ONLY its actual neighbors `[(v, weight), ...]`.
- **Space:** **`O(V + E)`**
- **Check if edge `(u, v)` exists:** `O(degree(u))`
- **Iterate all neighbors of `u`:** `O(degree(u))`
- **Best for:** **Sparse graphs** (almost all real-world networks, maps, social graphs!).

### Reading an Edge-List Graph from a File
Suppose `graph.txt` has `V E` on line 1, followed by `u v w` per edge:
```python
def load_weighted_graph_from_file(filepath, directed=False):
    with open(filepath, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
    V, E = map(int, lines[0].split())
    adj = {i: [] for i in range(V)}
    for line in lines[1:]:
        u, v, w = map(int, line.split())
        adj[u].append((v, w))
        if not directed:
            adj[v].append((u, w))
    return adj
```

---

## Viva Quick-Fire Questions
1. **Q:** *Why can't you just set `keys[idx] = None` when deleting from Linear Probing?*  
   **A:** Setting `None` breaks the probe chain for keys inserted later that wrapped past `idx`! You must place a special `DELETED` tombstone marker instead.
2. **Q:** *Why is Adjacency List preferred over Adjacency Matrix for `100,000` cities?*  
   **A:** A `100,000 x 100,000` matrix needs `10^10` cells (~80 GB RAM!), whereas an Adjacency List uses `O(V + E)` (a few megabytes).
