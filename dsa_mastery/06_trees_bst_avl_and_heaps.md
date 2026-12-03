# Guide 06: Trees, Binary Search Trees (BST), AVL, Red-Black, B/B+ Trees & Heaps
**Covers: DSA-1 Module 4 & DSA-2 Module 3**

---

## 1. Tree Terminology & Traversals
- **Root:** Top node (no parent). **Leaf:** Node with 0 children. **Height:** Longest path from root to a leaf.
- **Binary Tree:** Each node has at most 2 children (`left`, `right`).

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def inorder(root):    # Left -> Root -> Right (gives SORTED order in a BST!)
    return inorder(root.left) + [root.val] + inorder(root.right) if root else []

def preorder(root):   # Root -> Left -> Right (great for copying/serializing a tree)
    return [root.val] + preorder(root.left) + preorder(root.right) if root else []

def postorder(root):  # Left -> Right -> Root (great for deleting a tree / folder sizes)
    return postorder(root.left) + postorder(root.right) + [root.val] if root else []
```

---

## 2. Binary Search Tree (BST)
**Property:** For every node `X`, all keys in `X.left < X.val < all keys in X.right`.
- **Search / Insert / Delete:** **`O(h)`** where `h` is height:
  - Balanced tree: `h = O(log n)` (super fast!).
  - **Skewed tree** (e.g., inserting sorted `1, 2, 3, 4, 5`): degenerates into a linked list with **`h = O(n)`**!

```python
def bst_search(root, key):
    while root and root.val != key:
        root = root.left if key < root.val else root.right
    return root

def bst_insert(root, key):
    if not root:
        return TreeNode(key)
    if key < root.val:
        root.left = bst_insert(root.left, key)
    elif key > root.val:
        root.right = bst_insert(root.right, key)
    return root

def bst_delete(root, key):
    if not root:
        return None
    if key < root.val:
        root.left = bst_delete(root.left, key)
    elif key > root.val:
        root.right = bst_delete(root.right, key)
    else:
        # Case 1 & 2: 0 or 1 child
        if not root.left: return root.right
        if not root.right: return root.left
        # Case 3: 2 children -> replace with Inorder Successor (min of right subtree)
        succ = root.right
        while succ.left:
            succ = succ.left
        root.val = succ.val
        root.right = bst_delete(root.right, succ.val)
    return root
```

---

## 3. Balanced Trees: AVL, Red-Black, and B / B+ Trees

### A. AVL Tree (Strictly Height-Balanced BST)
- **Balance Factor (`BF`):** `height(left) - height(right)`. Must always stay in **`{-1, 0, +1}`**.
- Guarantees `h = O(log n)` always (fixes BST's skewed `O(n)` worst case!).
- **4 Imbalance Cases & Rotations:**
  1. **LL (Left-Left):** Right Rotation.
  2. **RR (Right-Right):** Left Rotation.
  3. **LR (Left-Right):** Left Rotate child, then Right Rotate root.
  4. **RL (Right-Left):** Right Rotate child, then Left Rotate root.

```python
def right_rotate(y):
    x = y.left
    T2 = x.right
    x.right = y
    y.left = T2
    # Update heights of y then x
    return x

def left_rotate(x):
    y = x.right
    T2 = y.left
    y.left = x
    x.right = T2
    # Update heights of x then y
    return y
```

### B. Red-Black Tree (Introduction)
- Every node is colored **Red** or **Black**; root is Black; no two consecutive Reds; every root-to-null path has the same count of Black nodes.
- **AVL vs Red-Black vs Unbalanced BST:**
  - **Unbalanced BST:** `O(n)` worst case, `O(1)` rotations.
  - **AVL:** Strictly balanced -> slightly faster lookups (`1.44 log n` max height), more rotations on insert/delete.
  - **Red-Black:** Slightly looser (`2 log n` max height) -> fewer rotations on insert/delete (used in C++ `std::map`, Java `TreeMap`, Linux scheduler!).

### C. B-Trees & B+ Trees (Database-Oriented Multi-Way Trees)
- Designed for **disk/SSD blocks**: instead of 2 children per node, each node holds hundreds of keys to minimize slow disk reads!
- **B-Tree:** Data pointers stored in both internal and leaf nodes.
- **B+ Tree:** All data pointers live **only in leaf nodes**, and leaves are linked together like a linked list -> makes range queries (`WHERE id BETWEEN 100 AND 500`) super fast!

---

## 4. Heaps & Priority Queues (DSA-2 Module 3)
A **Binary Heap** is a **complete binary tree** stored cleanly inside a **1D array/list**!
- For index `i`: `left = 2*i + 1`, `right = 2*i + 2`, `parent = (i - 1) // 2`.
- **Min-Heap:** `parent <= children` (root is always the minimum!).
- **Max-Heap:** `parent >= children` (root is always the maximum!).

### Heap Complexities
- Peek Min/Max: **`O(1)`**
- Insert (`push`) / Extract (`pop`): **`O(log n)`**
- Build Heap (`heapify` an array bottom-up): **`O(n)`** (NOT `O(n log n)`!)
- **Heap Sort:** **`O(n log n)`** worst-case time, **`O(1)`** extra space!

### Beginner Python Max-Heap & Heap Sort
```python
def sift_down(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        sift_down(arr, n, largest)

def heap_sort(arr):
    n = len(arr)
    # 1. Build Max-Heap bottom-up in O(n)
    for i in range(n // 2 - 1, -1, -1):
        sift_down(arr, n, i)
    # 2. Repeatedly swap max (root) to end and shrink heap
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        sift_down(arr, end, 0)
    return arr
```
*(In Python's standard library `import heapq`, `heapq` provides a Min-Heap via `heappush`, `heappop`, and `heapify` — used directly for Priority Queue simulation and Dijkstra's algorithm!)*

---

## Viva Quick-Fire Questions
1. **Q:** *How do you verify if a Binary Tree is a valid BST?*  
   **A:** Either check that its Inorder traversal is strictly increasing, or recursively pass `(min_bound, max_bound)` limits down the tree.
2. **Q:** *Why is `heapify` `O(n)` instead of `O(n log n)`?*  
   **A:** Half the nodes are leaves (height 0, 0 work), a quarter have height 1, and only 1 node (root) sifts down `log n` levels—the geometric series sums to `O(n)`.
