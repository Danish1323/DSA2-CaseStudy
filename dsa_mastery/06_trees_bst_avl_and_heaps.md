# Guide 06: Trees, BST, AVL, Red-Black, B/B+ Trees & Heaps (Zero to Pro)
**Covers: DSA-1 Module 4 & DSA-2 Module 3 (100% of Topics)**

---

## Part 1: Tree Basics & Binary Tree Traversals

### Essential Terminology (Know Every Word!)
```text
          (10)          <-- Root (Depth 0, Height 2)
         /    \
       (5)    (15)      <-- Internal Nodes (5 & 15 are Siblings)
      /  \       \
    (2)  (7)     (20)   <-- Leaves (0 children, Height 0)
```
- **Root:** Topmost node (no parent).
- **Parent / Child / Sibling:** `10` is parent of `5` and `15`; `5` and `15` are siblings.
- **Leaf:** Node with zero children (`2`, `7`, `20`).
- **Depth of node:** Number of edges from **root down to node** (`depth(10)=0`, `depth(2)=2`).
- **Height of node:** Number of edges on longest path from **node down to a leaf** (`height(leaf)=0`, `height(10)=2`).
- **Binary Tree:** Each node has **at most 2 children** (`left` and `right`).
  - *Full Binary Tree:* Every node has `0` or `2` children.
  - *Complete Binary Tree:* All levels completely filled except possibly the last, which fills strictly **left to right** (used by **Heaps**!).
  - *Perfect Binary Tree:* All internal nodes have `2` children and all leaves are at the same depth (`2^(h+1) - 1` nodes).

### Binary Tree Traversals (`O(n)` time, `O(h)` stack space)
Memory trick: Look at where **"Root (N)"** sits!
- **Preorder (`N -> L -> R`):** Visit Root **first**, then Left, then Right -> `[10, 5, 2, 7, 15, 20]`. *(Use: copying/serializing a tree!)*
- **Inorder (`L -> N -> R`):** Left, Root **in the middle**, Right -> `[2, 5, 7, 10, 15, 20]`. *(Magic: on a BST, Inorder ALWAYS gives sorted ascending order!)*
- **Postorder (`L -> R -> N`):** Left, Right, Root **last** -> `[2, 7, 5, 20, 15, 10]`. *(Use: deleting nodes bottom-up or summing folder sizes!)*
- **Level-Order (BFS Queue):** Level by level top-to-bottom -> `[10, 5, 15, 2, 7, 20]`.

```python
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def preorder(root):
    if root is None:
        return []
    return [root.val] + preorder(root.left) + preorder(root.right)

def inorder(root):
    if root is None:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)

def postorder(root):
    if root is None:
        return []
    return postorder(root.left) + postorder(root.right) + [root.val]

def level_order(root):
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(node.val)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result
```

---

## Part 2: Binary Search Tree (BST)

### The Golden Rule of a BST
For **every** node `X` in the tree:
- ALL values anywhere in `X.left` subtree are **`< X.val`**.
- ALL values anywhere in `X.right` subtree are **`> X.val`**.

### Search & Insert (`O(h)` time: `O(log n)` balanced, `O(n)` skewed)
```python
def bst_search(root, key):
    curr = root
    while curr is not None:
        if key == curr.val:
            return curr
        elif key < curr.val:
            curr = curr.left
        else:
            curr = curr.right
    return None

def bst_insert(root, key):
    if root is None:
        return TreeNode(key)
    if key < root.val:
        root.left = bst_insert(root.left, key)
    elif key > root.val:
        root.right = bst_insert(root.right, key)
    return root
```

### BST Deletion — The 3 Cases (Guaranteed Exam Question!)
When deleting node `X` containing `key`:
1. **Case 1 — Leaf (0 children):** Simply remove it (`return None`).
2. **Case 2 — 1 Child:** Replace `X` with its only child (`return X.left` or `return X.right`).
3. **Case 3 — 2 Children (Tricky!):** You can't just drop `X`—it has two subtrees! Find `X`'s **Inorder Successor** (the **smallest value in `X.right`**, found by going right once then all the way left!), copy its value into `X`, and recursively delete that duplicate successor from `X.right`! *(Note: that successor has at most 1 right child, so deleting it hits easy Case 1 or 2!)*

```python
def bst_delete(root, key):
    if root is None:
        return None
    if key < root.val:
        root.left = bst_delete(root.left, key)
    elif key > root.val:
        root.right = bst_delete(root.right, key)
    else:
        # Found the node to delete!
        if root.left is None:
            return root.right           # Case 1 & Case 2 (no left child)
        if root.right is None:
            return root.left            # Case 2 (no right child)

        # Case 3: 2 children -> find smallest node in right subtree
        successor = root.right
        while successor.left is not None:
            successor = successor.left
        root.val = successor.val
        root.right = bst_delete(root.right, successor.val)
    return root
```

### Why Unbalanced BSTs Break (`O(n)` Skewed Disaster)
If you insert `[10, 20, 30, 40, 50]` in sorted order into a plain BST, every item goes right—forming a **straight line (linked list)** of height `n`! Search drops from `O(log n)` to **`O(n)`**! That is WHY we invent **Self-Balancing Trees (AVL & Red-Black)**!

---

## Part 3: Balanced Trees — AVL, Red-Black, and B / B+ Trees

### 1. AVL Tree (Strictly Height-Balanced BST)
- **Balance Factor (`BF`) of node `N`:** `height(N.left) - height(N.right)`
- **AVL Invariant:** Every node MUST satisfy **`BF in {-1, 0, +1}`**.
- Whenever an insert/delete pushes `BF` to **`+2`** (left-heavy) or **`-2`** (right-heavy), we perform **O(1) Rotations** to restore balance while preserving BST order!

#### The 4 AVL Rotations (Visual Cheat-Sheet!)
```text
1. LL (Left-Left, BF = +2, left child BF >= 0)  -->  Single RIGHT Rotation on z:
        z                       y
       / \                     / \
      y   T4     =====>       x   z
     / \                         / \
    x  T3                       T3 T4

2. RR (Right-Right, BF = -2, right child BF <= 0) --> Single LEFT Rotation on z:
      z                         y
     / \                       / \
    T1  y        =====>       z   x
       / \                   / \
      T2  x                 T1 T2

3. LR (Left-Right, BF = +2, left child BF < 0) --> Left Rotate(y), then Right Rotate(z):
      z              z                 x
     / \            / \              /   \
    y   T4  ==>    x   T4   ==>     y     z
     \            /                / \   / \
      x          y                T1 T2 T3 T4

4. RL (Right-Left, BF = -2, right child BF > 0) --> Right Rotate(y), then Left Rotate(z):
    z              z                   x
     \              \                /   \
      y     ==>      x      ==>     z     y
     /                \
    x                  y
```

```python
class AVLNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.height = 1

def get_height(node):
    return node.height if node else 0

def get_bf(node):
    return get_height(node.left) - get_height(node.right) if node else 0

def right_rotate(z):
    y = z.left
    T3 = y.right
    y.right = z
    z.left = T3
    z.height = 1 + max(get_height(z.left), get_height(z.right))
    y.height = 1 + max(get_height(y.left), get_height(y.right))
    return y

def left_rotate(z):
    y = z.right
    T2 = y.left
    y.left = z
    z.right = T2
    z.height = 1 + max(get_height(z.left), get_height(z.right))
    y.height = 1 + max(get_height(y.left), get_height(y.right))
    return y

def avl_insert(root, key):
    if not root:
        return AVLNode(key)
    if key < root.val:
        root.left = avl_insert(root.left, key)
    elif key > root.val:
        root.right = avl_insert(root.right, key)
    else:
        return root

    root.height = 1 + max(get_height(root.left), get_height(root.right))
    bf = get_bf(root)

    # LL Case
    if bf > 1 and key < root.left.val:
        return right_rotate(root)
    # RR Case
    if bf < -1 and key > root.right.val:
        return left_rotate(root)
    # LR Case
    if bf > 1 and key > root.left.val:
        root.left = left_rotate(root.left)
        return right_rotate(root)
    # RL Case
    if bf < -1 and key < root.right.val:
        root.right = right_rotate(root.right)
        return left_rotate(root)

    return root
```

### 2. Red-Black Trees (Introduction)
Instead of checking exact height differences (`-1, 0, +1`), Red-Black trees color each node **Red** or **Black** following 5 rules:
1. Every node is Red or Black.
2. Root is always Black.
3. All `None` leaves are Black.
4. No two Red nodes can be parent-and-child (**No Red-Red!**).
5. Every path from a node to its `None` descendants contains the exact same number of **Black nodes**!
This guarantees longest path `<= 2 * shortest path` -> **`h <= 2 log2(n + 1)`** -> `O(log n)` guaranteed!

### Unbalanced BST vs. AVL vs. Red-Black Comparison (Syllabus Topic!)
| Feature | Unbalanced BST | AVL Tree | Red-Black Tree |
|---|---|---|---|
| **Search Worst Case** | `O(n)` (skewed!) | **`O(log n)`** (`<= 1.44 log n`, fastest lookups) | `O(log n)` (`<= 2 log n`) |
| **Insert / Delete Worst** | `O(n)` | `O(log n)` (may need multiple rotations on delete) | **`O(log n)` (at most 2–3 rotations!)** |
| **Best Used When** | Simple code / random data | **Read-heavy** workloads (lookups dominate) | **Write-heavy** maps/sets (C++ `std::map`, Java `TreeMap`, Linux scheduler) |

### 3. B-Trees & B+ Trees (Database Multi-Way Search Trees — DSA-1 Module 4)
Disks/SSDs read data in large **4 KB pages**. A binary tree has only 2 children per node, requiring ~20 slow disk jumps for 1,000,000 rows!
- **B-Tree:** Packs hundreds of keys & children into ONE node (`branching factor = 500`), shrinking tree height to **3–4 disk reads**! Keys + record pointers sit in both internal and leaf nodes.
- **B+ Tree (Used in PostgreSQL, MySQL InnoDB, File Systems):**
  - Internal nodes store **routing keys only** (fit even more children!).
  - **ALL data pointers sit exclusively in the leaves**, and **all leaves link together horizontally** (`leaf1 -> leaf2 -> leaf3`), making SQL range queries (`BETWEEN 1000 AND 2000`) blazingly fast!

---

## Part 4: Heaps, Heapify, Heap Sort & Priority Queues (DSA-2 Module 3)

### 1. What Is a Binary Heap?
A **Binary Heap** is a **Complete Binary Tree** stored inside a plain **1D Python `list`** (zero pointer overhead!):
```text
Tree view (Max-Heap):              Array view:
         (50)                      index:  0    1    2    3    4
        /    \                     value: [50, 30,  40,  10,  20]
     (30)    (40)
     /  \
   (10) (20)
```
**Index Math (for 0-based index `i`):**
- `left_child(i) = 2 * i + 1`
- `right_child(i) = 2 * i + 2`
- `parent(i) = (i - 1) // 2`

**Heap Property:**
- **Max-Heap:** `parent >= both children` -> maximum is ALWAYS at `arr[0]`!
- **Min-Heap:** `parent <= both children` -> minimum is ALWAYS at `arr[0]`!
*(Notice: a Heap is NOT fully sorted! Only parent-child relationships are ordered, which is why `peek()` is `O(1)` and `insert/pop` are `O(log n)`!)*

### 2. Core Heap Operations: `sift_up` (Insert) & `sift_down` (Extract / Heapify)
- **Insert into Max-Heap (`O(log n)`):** Append new value at the **end** of the array (`arr.append(val)`), then swap upward with its parent (`sift_up`) while `val > parent`!
- **Extract Max (`O(log n)`):** Save `arr[0]`, move the **last** element `arr.pop()` into `arr[0]`, then push it down (`sift_down`) swapping with the **larger** child until heap order is restored!

```python
class MaxHeap:
    def __init__(self):
        self.heap = []

    def push(self, val):
        self.heap.append(val)
        idx = len(self.heap) - 1
        # Sift up
        while idx > 0:
            parent = (idx - 1) // 2
            if self.heap[idx] > self.heap[parent]:
                self.heap[idx], self.heap[parent] = self.heap[parent], self.heap[idx]
                idx = parent
            else:
                break

    def pop_max(self):
        if not self.heap:
            return None
        top = self.heap[0]
        last = self.heap.pop()
        if self.heap:
            self.heap[0] = last
            sift_down_max(self.heap, len(self.heap), 0)
        return top

def sift_down_max(arr, n, i):
    while True:
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2
        if left < n and arr[left] > arr[largest]:
            largest = left
        if right < n and arr[right] > arr[largest]:
            largest = right
        if largest == i:
            break
        arr[i], arr[largest] = arr[largest], arr[i]
        i = largest
```

### 3. Building a Heap (`heapify` in `O(n)`!) & Heap Sort (`O(n log n)`, `O(1)` space!)
- **Naive build:** Insert `n` items one by one -> `O(n log n)`.
- **Floyd's Bottom-Up `heapify` (`O(n)`!):** Leaves (`indices n//2 .. n-1`) have 0 children so they are already valid heaps! Start from the last non-leaf `n // 2 - 1` down to `0` and call `sift_down`. Because most nodes sit near the bottom with height `0` or `1`, total work sums to **`O(n)`**!
- **Heap Sort:**
  1. Build Max-Heap (`O(n)`).
  2. Repeatedly swap `arr[0]` (max) with `arr[end]` (last unsorted slot), shrink heap size `end` by 1, and `sift_down(arr, end, 0)`.

```python
def heap_sort(arr):
    n = len(arr)
    # Phase 1: Build Max-Heap in O(n)
    for i in range(n // 2 - 1, -1, -1):
        sift_down_max(arr, n, i)
    # Phase 2: Pop max to the end one by one in O(n log n)
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        sift_down_max(arr, end, 0)
    return arr
```

### 4. Priority Queue Simulation Using Python's `heapq`
Python's built-in `heapq` is a **Min-Heap**! *(Tip: to simulate a **Max-Heap** with `heapq`, simply push `-priority`!)*
```python
import heapq

# ER Triage Simulation: lower priority number = more urgent!
er_queue = []
heapq.heappush(er_queue, (2, "Broken Arm"))
heapq.heappush(er_queue, (1, "Chest Pain"))
heapq.heappush(er_queue, (3, "Mild Fever"))

while er_queue:
    priority, patient = heapq.heappop(er_queue)
    print(f"Treating priority {priority}: {patient}")
# Output order: Chest Pain (1) -> Broken Arm (2) -> Mild Fever (3)
```

---

## Part 5: Viva Quick-Fire Questions (DSA-1 Mod 4 & DSA-2 Mod 3)
1. **Q:** *Why does Inorder traversal of a BST produce sorted output?*  
   **A:** Because Inorder visits `Left` (everything `< root`), then `root`, then `Right` (everything `> root`) recursively at every level.
2. **Q:** *When deleting a BST node with 2 children, what can replace it?*  
   **A:** Either its **Inorder Successor** (minimum of right subtree) OR its **Inorder Predecessor** (maximum of left subtree)—both keep the BST property intact!
3. **Q:** *What is the Balance Factor of an AVL node and when do you do LR rotation?*  
   **A:** `BF = height(left) - height(right)` (must stay in `-1, 0, +1`). You do LR when `BF = +2` (left heavy) AND the left child is right-heavy (`BF < 0`).
4. **Q:** *Compare Heap Sort vs Quick Sort vs Merge Sort.*  
   **A:** Heap Sort guarantees `O(n log n)` worst case with **`O(1)` extra space** (unlike Merge Sort's `O(n)` and Quick Sort's `O(n^2)` worst case), though Quick Sort is usually faster in RAM due to better cache locality, and Heap Sort is unstable.
