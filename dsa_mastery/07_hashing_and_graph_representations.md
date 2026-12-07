# Guide 07: Hashing, Collision Handling & Graph Representations (Zero to Pro)
**Covers: DSA-1 Module 5 (Basics) & DSA-2 Module 4 (100% of Topics)**

---

## Part 1: Hashing & Hash Tables (How `dict` and `set` Achieve `O(1)`!)

### 1. The Big Idea Behind Hashing
Suppose you store student records by `student_id` (`104291`, `983120`, ...):
- **Unsorted array:** Search takes `O(n)`.
- **Sorted array + Binary Search:** Search takes `O(log n)`, insert takes `O(n)`.
- **Direct Array (`arr[student_id]`):** Instant `O(1)` lookup, **but** wastes gigabytes of RAM if IDs go up to `999,999,999`!

**Hashing solves both!** Keep a small array of size **`M`** (say `M = 11` buckets), and run keys through a deterministic math rule called a **Hash Function `h(key)`** that squeezes ANY key (number, string) into a valid array slot `0 .. M - 1`!

### Common Hash Functions
1. **Division Method:** `h(k) = k % M` *(Pick `M` as a **prime number** far from powers of 2 so patterns in keys don't all hit the same bucket!)*
2. **String Hashing (Polynomial Rolling Hash):** Convert `"cat"` using ASCII codes: `(ord('c')*31^2 + ord('a')*31 + ord('t')) % M`.
3. **Good Hash Function Rules:** Fast `O(1)` to compute, deterministic (same key ALWAYS gives same index), and spreads keys uniformly across `0 .. M - 1`.

### Load Factor (`alpha`) & Rehashing
$$\alpha = \frac{N \text{ (number of stored items)}}{M \text{ (number of buckets)}}$$
- If `alpha` grows too large (e.g., `> 0.7` in Open Addressing or `> 1.0` in Chaining), collisions spike and speed degrades toward `O(n)`!
- **Rehashing:** Allocate a new table roughly `2x` bigger (next prime) and re-insert every existing key using the new `% M_new`. Amortized cost remains **`O(1)`**!

---

## 2. Collision Handling (When `h(k1) == h(k2)`)

By the **Pigeonhole Principle**, two different keys will eventually land on the same index (e.g., `15 % 11 = 4` and `26 % 11 = 4`). That's a **Collision**. There are two main families to fix it:

### Family 1: Separate Chaining (Open Hashing)
Every bucket `table[idx]` holds a **Linked List (or Python list)** of all `(key, value)` pairs that hashed to `idx`.
```text
Index
  0 : []
  1 : [(12, "Ali")]
  ...
  4 : [(15, "Sam") -> (26, "Zoya")]   <-- Both hashed to 4! Stored in a chain.
```
- **Average Search / Insert / Delete:** `O(1 + alpha)` = **`O(1)`** when `alpha` is small.
- **Worst Case (all keys collide into 1 bucket):** `O(n)`.
- **Advantage:** Simple deletion, handles `alpha > 1` without crashing!

```python
class HashTableChaining:
    def __init__(self, capacity=11):
        self.capacity = capacity
        self.buckets = [[] for _ in range(capacity)]

    def _hash(self, key):
        return hash(key) % self.capacity

    def put(self, key, value):
        idx = self._hash(key)
        bucket = self.buckets[idx]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)   # Update existing key
                return
        bucket.append((key, value))        # Insert new key

    def get(self, key):
        idx = self._hash(key)
        for k, v in self.buckets[idx]:
            if k == key:
                return v
        return None

    def delete(self, key):
        idx = self._hash(key)
        bucket = self.buckets[idx]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                return True
        return False
```

---

### Family 2: Open Addressing (Closed Hashing — Everything Lives Inside One Flat Array!)
No linked lists! If slot `idx` is occupied, **probe** (step forward) using a formula until finding an empty slot (`M` must be `> N`!).

#### A. Linear Probing: `(h(k) + i) % M` for `i = 0, 1, 2, ...`
**Dry Run** (`M = 7`, `h(k) = k % 7`, insert `50, 700, 76, 85`):
- `50 % 7 = 1` -> put at slot `1`.
- `700 % 7 = 0` -> put at slot `0`.
- `76 % 7 = 6` -> put at slot `6`.
- `85 % 7 = 1` -> **Collision at 1!** Try `(1 + 1) % 7 = 2` -> empty! Put at slot `2`!

**Disadvantage — Primary Clustering:** Occupied slots clump into long contiguous runs (`[0, 1, 2, 3, ...]`), so new collisions must walk past the entire cluster!

**THE TOMBSTONE DELETION BUG (Classic Viva Question!):**
Suppose we inserted `50` (at slot `1`) and `85` (probed past `1` -> landed at slot `2`).
Now we **delete `50`** by setting `keys[1] = None`!
Next time we search for `85`: `85 % 7 = 1`, we see `keys[1] == None`, and **WRONGLY stop thinking `85` doesn't exist!**
**Fix:** Never write `None` when deleting—write a special **`_DELETED` tombstone sentinel**! Searches walk *past* tombstones, while inserts can *reuse* them!

```python
_DELETED = object()   # Unique marker distinct from None and any user key

class HashTableLinearProbing:
    def __init__(self, capacity=11):
        self.capacity = capacity
        self.keys = [None] * capacity
        self.vals = [None] * capacity

    def _hash(self, key):
        return hash(key) % self.capacity

    def put(self, key, val):
        idx = self._hash(key)
        first_deleted = -1
        for _ in range(self.capacity):
            if self.keys[idx] is None:
                target = first_deleted if first_deleted != -1 else idx
                self.keys[target] = key
                self.vals[target] = val
                return True
            if self.keys[idx] is _DELETED and first_deleted == -1:
                first_deleted = idx
            elif self.keys[idx] == key:
                self.vals[idx] = val
                return True
            idx = (idx + 1) % self.capacity
        if first_deleted != -1:
            self.keys[first_deleted] = key
            self.vals[first_deleted] = val
            return True
        raise RuntimeError("Hash table is full!")

    def get(self, key):
        idx = self._hash(key)
        for _ in range(self.capacity):
            if self.keys[idx] is None:
                return None               # Truly empty slot -> key not in table!
            if self.keys[idx] is not _DELETED and self.keys[idx] == key:
                return self.vals[idx]
            idx = (idx + 1) % self.capacity
        return None

    def delete(self, key):
        idx = self._hash(key)
        for _ in range(self.capacity):
            if self.keys[idx] is None:
                return False
            if self.keys[idx] is not _DELETED and self.keys[idx] == key:
                self.keys[idx] = _DELETED  # Place tombstone!
                self.vals[idx] = None
                return True
            idx = (idx + 1) % self.capacity
        return False
```

#### B. Quadratic Probing: `(h(k) + i^2) % M` for `i = 0, 1, 2, ...`
Instead of stepping `+1, +2, +3` (creating clusters), jump `+0, +1, +4, +9, +16...` modulo `M`!
- **Pros:** Eliminates Primary Clustering!
- **Cons:** Suffers from mild *Secondary Clustering* (keys with the same initial hash follow the same jump path), and requires `M` to be prime and `alpha <= 0.5` to guarantee finding an open slot!

### Comparison of Collision Techniques
| Feature | Separate Chaining | Linear Probing | Quadratic Probing |
|---|---|---|---|
| **Memory Layout** | Array + linked lists/buckets | Single flat array | Single flat array |
| **Max Load Factor (`alpha`)** | Can exceed `1.0` | Must stay `< 1.0` (`< 0.7` ideal) | Must stay `< 0.5` (`M` prime) |
| **Clustering** | None | **Primary Clustering** | Secondary Clustering |
| **Deletion** | Easy (`pop` from bucket) | Needs **Tombstone** | Needs **Tombstone** |
| **CPU Cache Locality** | Fair (pointer chasing) | **Best** (contiguous slots!) | Good |

---

## Part 2: Graph Representations (DSA-1 Mod 5 & DSA-2 Mod 4)

### 1. Graph Basics
A **Graph `G = (V, E)`** consists of:
- **Vertices / Nodes (`V`):** Entities (cities, people, grid pixels).
- **Edges (`E`):** Connections between pairs `(u, v)`.

**Key Graph Types:**
- **Undirected Graph:** Two-way edges (`u <-> v`, like Facebook friendships). Edge `(u, v)` adds BOTH `u -> v` and `v -> u`.
- **Directed Graph (Digraph):** One-way arrows (`u -> v`, like Instagram follows or one-way streets).
- **Weighted Graph:** Edges have numeric costs `w` (road distance in km, ticket price).
- **Degree:** Number of edges touching vertex `u` (in directed graphs: **in-degree** = arrows coming in, **out-degree** = arrows going out).

---

### 2. Representation 1: Adjacency Matrix (`V x V` 2D Table)
Create a `V x V` grid `matrix`:
- **Unweighted:** `matrix[u][v] = 1` if edge `u -> v` exists, else `0`.
- **Weighted:** `matrix[u][v] = w` if edge exists, else `float("inf")` (with `0` on diagonal `matrix[u][u]`).
- **Undirected:** Symmetric (`matrix[u][v] == matrix[v][u]`).

```python
class GraphMatrix:
    def __init__(self, num_vertices, directed=False, weighted=False):
        self.V = num_vertices
        self.directed = directed
        self.weighted = weighted
        default = float("inf") if weighted else 0
        self.mat = [[default] * num_vertices for _ in range(num_vertices)]
        if weighted:
            for i in range(num_vertices):
                self.mat[i][i] = 0

    def add_edge(self, u, v, weight=1):
        val = weight if self.weighted else 1
        self.mat[u][v] = val
        if not self.directed:
            self.mat[v][u] = val
```

---

### 3. Representation 2: Adjacency List (Dictionary / List of Lists)
Each vertex `u` stores a list of **only** its actual neighbors: `(v, weight)` (or just `v` if unweighted).
```text
0 -> [(1, 4), (2, 1)]
1 -> [(0, 4), (3, 2)]
2 -> [(0, 1), (3, 5)]
3 -> [(1, 2), (2, 5)]
```
```python
class GraphList:
    def __init__(self, num_vertices, directed=False):
        self.V = num_vertices
        self.directed = directed
        self.adj = {i: [] for i in range(num_vertices)}

    def add_edge(self, u, v, weight=1):
        self.adj[u].append((v, weight))
        if not self.directed:
            self.adj[v].append((u, weight))
```

---

### 4. Reading a Graph From a File (Syllabus Requirement!)
Assume `graph.txt` has `V E` on line 1, followed by `u v w` per edge:
```python
def load_graph_from_file(filepath, directed=False):
    with open(filepath, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
    num_v, _ = map(int, lines[0].split())
    g = GraphList(num_v, directed=directed)
    for line in lines[1:]:
        parts = list(map(int, line.split()))
        u, v = parts[0], parts[1]
        w = parts[2] if len(parts) == 3 else 1
        g.add_edge(u, v, w)
    return g
```

---

### 5. Adjacency Matrix vs. Adjacency List Comparison (Guaranteed Exam Table!)

| Operation / Property | Adjacency Matrix | Adjacency List |
|---|---|---|
| **Memory Space** | **`O(V^2)`** (always!) | **`O(V + E)`** (only stores real edges!) |
| **Check if edge `(u, v)` exists** | **`O(1)`** (`mat[u][v]`) | `O(degree(u))` |
| **Iterate all neighbors of `u`** | `O(V)` (must scan whole row!) | **`O(degree(u))`** (fast!) |
| **Add an edge `(u, v)`** | `O(1)` | `O(1)` |
| **BFS / DFS Traversal Time** | `O(V^2)` | **`O(V + E)`** |
| **Best For** | **Dense graphs** (`E ~ V^2`), tiny `V` | **Sparse graphs** (`E << V^2`), real-world networks |

> **Connection to Case Study No. 124 (Flood Fill):** On a `600 x 600` image, `V = 360,000` pixels! An Adjacency Matrix would require `360,000^2` = **129.6 billion entries** (~1 TB of RAM!). Even an explicit Adjacency List isn't needed because grid neighbors `(r ± 1, c)` and `(r, c ± 1)` can be computed implicitly on the fly in **`O(1)` zero extra memory**!

---

## Viva Quick-Fire Questions (DSA-2 Module 4)
1. **Q:** *Why do hash tables use a prime number of buckets `M`?*  
   **A:** Keys often share common factors (e.g., all multiples of 4 or 10). Modulo a prime `M` breaks alignment with key patterns and distributes keys much more evenly.
2. **Q:** *Why does Linear Probing suffer from Primary Clustering while Quadratic Probing doesn't?*  
   **A:** Linear probing steps by `+1`, so adjacent occupied slots merge into ever-larger contiguous blocks that catch even more collisions. Quadratic probing jumps by `+1, +4, +9...`, scattering probes across the table.
3. **Q:** *When is an Adjacency Matrix actually BETTER than an Adjacency List?*  
   **A:** When the graph is **dense** (`E` close to `V^2`) or when `O(1)` edge-existence queries (`is_connected(u, v)`) dominate, such as Floyd-Warshall all-pairs shortest paths.
