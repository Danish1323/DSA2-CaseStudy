# Guide 02: Searching, Sorting, File Organization, Greedy & Dynamic Programming
**Covers: DSA-1 Modules 2 & 6**

---

## Part A: Searching Algorithms

### 1. Linear Search — `O(n)` time, `O(1)` space
Check elements one by one from left to right. Works on **unsorted** or sorted arrays.
```python
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1
```

### 2. Binary Search — `O(log n)` time, `O(1)` space
**Precondition:** Array MUST be **sorted**! Repeatedly cuts the search space in half.
```python
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1    # Target is in the right half
        else:
            right = mid - 1   # Target is in the left half
    return -1
```
**Dry Run** on `[2, 5, 8, 12, 16, 23]`, `target = 16`:
- `left=0, right=5 -> mid=2 (arr[2]=8 < 16)` -> `left=3`.
- `left=3, right=5 -> mid=4 (arr[4]=16 == 16)` -> returns `4` in just 2 steps!

---

## Part B: Sorting Algorithms (Comparison & Code)

### Comparison Table (Memorize for Viva!)
| Algorithm | Best | Average | Worst | Extra Space | Stable? | Key Idea |
|---|---|---|---|---|---|---|
| **Bubble Sort** | `O(n)`* | `O(n^2)` | `O(n^2)` | `O(1)` | Yes | Swap adjacent out-of-order pairs |
| **Selection Sort** | `O(n^2)` | `O(n^2)` | `O(n^2)` | `O(1)` | No | Pick minimum & swap to front |
| **Insertion Sort** | `O(n)` | `O(n^2)` | `O(n^2)` | `O(1)` | Yes | Insert each item into sorted left part |
| **Merge Sort** | `O(n log n)` | `O(n log n)` | `O(n log n)` | `O(n)` | Yes | Divide in half, sort, merge |
| **Quick Sort** | `O(n log n)` | `O(n log n)` | `O(n^2)` | `O(log n)` | No | Partition around a pivot |

*\*Bubble sort is `O(n)` best case only if we use a `swapped` flag to stop early.*
*(Stability means equal elements keep their original relative order.)*

### Beginner Python Implementations

#### 1. Bubble Sort
```python
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr
```

#### 2. Selection Sort
```python
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr
```

#### 3. Insertion Sort (Best for nearly-sorted or tiny arrays!)
```python
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr
```

#### 4. Merge Sort (Divide & Conquer — Guaranteed `O(n log n)`)
```python
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    res, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            res.append(left[i]); i += 1
        else:
            res.append(right[j]); j += 1
    res.extend(left[i:])
    res.extend(right[j:])
    return res
```

#### 5. Quick Sort (Fastest in practice due to cache locality & in-place partitioning)
```python
def quick_sort(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low < high:
        p = partition(arr, low, high)
        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)
    return arr

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1
```
**Why is Quick Sort worst-case `O(n^2)`?** If the array is already sorted and you always pick the last element as pivot, one side has `0` elements and the other has `n - 1`. Choosing a random pivot fixes this in practice!

---

## Part C: File Organization (DSA-1 Module 6)
How records are stored and retrieved on disk:
1. **Sequential File Organization:** Records stored one after another in order (e.g., sorted by ID). Great for batch reading all records; slow `O(n)` for random lookups and costly for insertions.
2. **Indexed Sequential Access Method (ISAM):** Data stored sequentially PLUS an **index** (like a book's table of contents pointing to blocks/pages). Supports both fast sequential scans and quick `O(log n)` indexed lookups.
3. **Direct Access (Hashed) File Organization:** A **hash function** maps a record's key directly to its disk block address (`h(key) -> address`), giving **`O(1)`** average lookup without scanning! Collisions are handled via overflow buckets/chaining.

---

## Part D: Greedy Algorithms vs. Dynamic Programming (DSA-1 Module 6)

### 1. Greedy Algorithms
- **Idea:** Always make the **locally best choice right now**, hoping it leads to the global optimum. Never looks back or re-evaluates!
- **When it works:** Needs the *Greedy Choice Property* (e.g., Activity Selection, Fractional Knapsack, **Dijkstra's Shortest Path**, **Prim's & Kruskal's MST**).
- **Classic Example — Coin Change (Standard US/Indian Coins `[1, 2, 5, 10]`):** Always pick the largest coin `<= amount`. *(Warning: Greedy FAILS for arbitrary coin sets like `[1, 3, 4]` for target `6`: greedy picks `4+1+1=3 coins`, optimal is `3+3=2 coins`!)*

### 2. Dynamic Programming (DP)
- **Idea:** Solve overlapping subproblems **once** and store their answers (**Memoization** = Top-Down recursion + cache; **Tabulation** = Bottom-Up table).
- **Two Requirements:** (1) Overlapping Subproblems, (2) Optimal Substructure.
- **Classic Example — Fibonacci in `O(n)` time, `O(1)` space (vs `O(2^n)` naive recursion):**
```python
def fib_dp(n):
    if n <= 1:
        return n
    prev2, prev1 = 0, 1
    for _ in range(2, n + 1):
        prev2, prev1 = prev1, prev1 + prev2
    return prev1
```
- **Classic Example 2 — Climbing Stairs / Coin Change (Min Coins) using Bottom-Up Table:**
```python
def min_coins(coins, amount):
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    for x in range(1, amount + 1):
        for c in coins:
            if x - c >= 0:
                dp[x] = min(dp[x], dp[x - c] + 1)
    return dp[amount] if dp[amount] != float("inf") else -1
```

---

## Viva Quick-Fire Questions
1. **Q:** *When would you pick Insertion Sort over Quick Sort?*  
   **A:** On very small arrays (`n < 20`) or nearly sorted data, where Insertion Sort runs in `O(n)` with tiny constant overhead.
2. **Q:** *Why is Merge Sort preferred for linked lists and external disk sorting?*  
   **A:** It doesn't need random index access (`arr[i]`) and accesses data sequentially, always guaranteeing `O(n log n)`.
3. **Q:** *Greedy vs DP — what is the core difference?*  
   **A:** Greedy makes one irreversible choice per step without solving all subproblems; DP explores and stores solutions to all overlapping subproblems before choosing the best.
