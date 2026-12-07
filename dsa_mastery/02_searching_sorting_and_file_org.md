# Guide 02: Searching, Sorting, File Organization, Greedy & Dynamic Programming
**Covers: DSA-1 Modules 2 & 6 (100% of Topics)**

---

## Part 1: Searching Algorithms

### 1. Linear Search — Works on ANY Array
**Intuition:** You lost your keys in 10 closed boxes arranged randomly. There is no shortcut—open Box 0, then Box 1, then Box 2, until you find them.
```python
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i  # Found at index i
    return -1         # Not found
```
- **Best Case:** `O(1)` (at `arr[0]`).
- **Worst & Average Case:** `O(n)` (at end or missing).
- **Space:** `O(1)`.
- **When to use:** Unsorted data, tiny arrays, or searching once (sorting first costs `O(n log n)`, which is slower than one `O(n)` scan!).

---

### 2. Binary Search — The `O(log n)` Superpower
**Mandatory Precondition:** The array **MUST BE SORTED** (or have a monotonic True/False boundary)!

**Everyday Analogy:** Guess a secret number between `1` and `100`.
- Foolish guess: `1? 2? 3? ...` (up to 100 guesses).
- Smart guess: Pick the middle **`50`**. If told *"Too small!"*, you instantly threw away `1..50`! Next guess `75`, then `88`, ... guaranteed in at most **7 guesses**!

```python
def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:                     # Note <= so we check when left == right!
        mid = left + (right - left) // 2     # Prevents integer overflow in C/Java
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1                   # Target MUST be strictly to the right of mid
        else:
            right = mid - 1                  # Target MUST be strictly to the left of mid

    return -1
```

#### Step-by-Step Dry Run: `arr = [3, 8, 14, 21, 35, 42, 60]`, `target = 42`
| Step | `left` | `right` | `mid` | `arr[mid]` | Comparison | Next Action |
|---|---:|---:|---:|---:|---|---|
| 1 | `0` | `6` | `3` | `21` | `21 < 42` | Discard `0..3` -> `left = 4` |
| 2 | `4` | `6` | `5` | `42` | `42 == 42` | **Return `5`!** |

#### Why Write `left + (right - left) // 2` Instead of `(left + right) // 2`?
In Python integers grow arbitrarily, so `(left + right)` never overflows. **In C, C++, and Java**, if `left` and `right` are near `2 billion`, `left + right` overflows a 32-bit `int` into a negative number! Writing `left + (right - left) // 2` computes the exact same midpoint safely—examiners LOVE seeing this!

#### Pro Variation: Finding the *First* Occurrence (Lower Bound)
Suppose `arr = [1, 2, 2, 2, 5]` and `target = 2`. Standard binary search returns index `2` (middle `2`), NOT index `1` (first `2`). To get the **first** `2`, save `mid` as a candidate answer and **keep searching left**!
```python
def find_first_occurrence(arr, target):
    left, right = 0, len(arr) - 1
    ans = -1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            ans = mid          # Record match, but check if an earlier one exists!
            right = mid - 1
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return ans
```

---

## Part 2: Sorting Algorithms (All 5 Explained From Scratch)

Before coding, learn two key properties examiners always ask:
1. **In-Place:** Uses `O(1)` (or `O(log n)` stack) extra RAM rather than copying the whole array (`O(n)`).
2. **Stable:** If two items have the same key (say `(90, "Alice")` and `(90, "Bob")`), a **stable** sort guarantees `"Alice"` stays before `"Bob"`!

### Master Comparison Table
| Algorithm | Best | Average | Worst | Extra Space | In-Place? | Stable? | Best Use Case |
|---|---|---|---|---|---|---|---|
| **Bubble Sort** | `O(n)`* | `O(n^2)` | `O(n^2)` | `O(1)` | Yes | **Yes** | Teaching / detecting already-sorted list |
| **Selection Sort** | `O(n^2)` | `O(n^2)` | `O(n^2)` | `O(1)` | Yes | No | When memory writes/swaps are very costly (at most `n-1` swaps!) |
| **Insertion Sort** | **`O(n)`** | `O(n^2)` | `O(n^2)` | `O(1)` | Yes | **Yes** | Nearly-sorted data, tiny arrays (`n < 20`), online streaming |
| **Merge Sort** | `O(n log n)` | `O(n log n)` | **`O(n log n)`** | `O(n)` | No | **Yes** | Linked lists, external disk sort, guaranteed worst case |
| **Quick Sort** | `O(n log n)` | `O(n log n)` | `O(n^2)` | `O(log n)` | Yes | No | General-purpose in-RAM array sorting (fastest constants!) |

*\*Bubble Sort gets `O(n)` best case ONLY with the early-exit `swapped` flag.*

---

### 1. Bubble Sort (Swap Neighbors Until Biggest "Bubbles" to the End)
**Dry Run on `[5, 1, 4, 2]`:**
- **Pass 1:** `(5,1)->[1,5,4,2]`, `(5,4)->[1,4,5,2]`, `(5,2)->[1,4,2, 5]` (`5` is locked at end!).
- **Pass 2:** `(1,4)` ok, `(4,2)->[1,2, 4, 5]` (`4` locked!).
- **Pass 3:** `(1,2)` ok -> `swapped == False` -> **Stop early!**

```python
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):   # Last i elements are already in final place
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:                 # Already sorted -> best case O(n)!
            break
    return arr
```

---

### 2. Selection Sort (Find the Minimum, Put It in Front)
**Intuition:** Scan the unsorted portion `i..n-1` to find the **smallest** item, then swap it once into position `i`.
**Why is Selection Sort UNSTABLE?** Consider `[4a, 4b, 1]`. Pass 1 finds minimum `1` at index 2 and swaps it with `4a` at index 0 -> `[1, 4b, 4a]`! Now `4b` jumped ahead of `4a`!
```python
def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr
```
*(Fact for viva: Selection Sort does **at most `n - 1` swaps**, fewer than Bubble or Insertion Sort!)*

---

### 3. Insertion Sort (Sorting Playing Cards in Your Hand)
**Intuition:** Your left hand holds sorted cards `[2, 5, 8]`. You pick up `4`. You slide `8` right, slide `5` right, and drop `4` into the empty spot after `2` -> `[2, 4, 5, 8]`!
```python
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]                 # Card currently picked up
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]      # Shift bigger card one slot right
            j -= 1
        arr[j + 1] = key             # Drop key into opened spot
    return arr
```
- **Why is Best Case `O(n)`?** If the array is already sorted (`arr[j] > key` is always False), the `while` loop runs **0 times**! On a nearly-sorted array, it's blazingly fast (`O(n + inversions)`).

---

### 4. Merge Sort (Divide & Conquer — Guaranteed `O(n log n)`)
**Visual Tree on `[38, 27, 43, 3]`:**
```text
        [38, 27, 43, 3]         <- Level 0: 1 array of n
           /       \
      [38, 27]    [43, 3]       <- Level 1: 2 arrays of n/2
       /   \       /   \
     [38] [27]   [43]  [3]      <- Level 2: base case (len <= 1)
       \   /       \   /
      [27, 38]    [3, 43]       <- Merge pairs in O(n)
           \       /
        [3, 27, 38, 43]         <- Final sorted merge in O(n)
```
**Why `O(n log n)`?** There are **`log2(n)` levels** (halving `n` down to `1`), and merging across ALL blocks at any single level touches every element once (**`O(n)` per level**). Total = `O(n) * log(n) = O(n log n)`!

```python
def merge_sort(arr):
    if len(arr) <= 1:                      # Base case: 0 or 1 item is already sorted!
        return arr

    mid = len(arr) // 2
    left_sorted = merge_sort(arr[:mid])    # Recursively sort left half
    right_sorted = merge_sort(arr[mid:])   # Recursively sort right half
    return merge_two_sorted(left_sorted, right_sorted)

def merge_two_sorted(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:            # <= keeps it STABLE!
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])                # Copy any leftover tail
    merged.extend(right[j:])
    return merged
```

---

### 5. Quick Sort (Partition Around a Pivot)
**Intuition:** Pick one item as the **pivot** (say, the last item). Rearrange the array so:
- Everything `<= pivot` goes to its **LEFT**
- Everything `> pivot` goes to its **RIGHT**
Now **the pivot is permanently in its final sorted index!** Repeat on the left and right halves.

**Dry Run of `partition([10, 80, 30, 90, 40], low=0, high=4)` (`pivot = 40`):**
- `i = -1` (boundary of items `<= 40`).
- `j=0 (10 <= 40)`: `i=0`, swap `arr[0], arr[0]` -> `[10, 80, 30, 90, 40]`
- `j=1 (80 > 40)`: skip
- `j=2 (30 <= 40)`: `i=1`, swap `arr[1], arr[2]` -> `[10, 30, 80, 90, 40]`
- `j=3 (90 > 40)`: skip
- End loop: swap `arr[i+1]` (`80`) with `pivot` (`40`) -> **`[10, 30, 40, 90, 80]`**. Return pivot index `2`!

```python
import random

def quick_sort(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low < high:
        p = randomized_partition(arr, low, high)
        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)
    return arr

def randomized_partition(arr, low, high):
    # Picking a random pivot avoids O(n^2) worst case on already-sorted input!
    rand_idx = random.randint(low, high)
    arr[rand_idx], arr[high] = arr[high], arr[rand_idx]

    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1
```
- **Why does Quick Sort degrade to `O(n^2)` without randomization?** On `[1, 2, 3, 4, 5]`, always picking the last element leaves `4` elements on the left and `0` on the right (`n + (n-1) + ... + 1 = O(n^2)`). Randomizing the pivot makes expected runtime `O(n log n)` on ALL inputs!

---

## Part 3: File Organization (DSA-1 Module 6)

Files live on slow **disk/SSD**, where reading scattered locations takes thousands of times longer than RAM. Three ways databases/OS organize records on disk:

| Method | How Records Are Stored | Search Time | Insert / Update | Best Use Case |
|---|---|---|---|---|
| **1. Sequential File** | Stored back-to-back in sorted key order (e.g., ID `1, 2, 3...`) | `O(n)` scan (or `O(log n)` binary search on fixed-size records) | **Very Slow `O(n)`** (must rewrite file to insert in middle!) | Monthly payroll / batch processing every record |
| **2. Indexed Sequential (ISAM)** | Sequential data blocks + a small multi-level **Index Table** (like a book's index) pointing to block ranges | **Fast `O(log n)`** (check index, jump directly to 1 disk block!) | Moderate (uses overflow pages until reorganized) | Banking / databases needing BOTH fast lookups & sorted range scans |
| **3. Direct Access (Hashed File)** | A **hash function** `h(key) -> disk_block_number` jumps directly to the block! | **`O(1)` average** (1 disk read!) | **`O(1)`** (overflow chain if bucket full) | Instant exact-key lookup (`WHERE user_id = 9812`); terrible for range queries! |

---

## Part 4: Greedy Algorithms vs. Dynamic Programming (DSA-1 Module 6)

Both solve **optimization problems** ("find the minimum cost / maximum profit"). How do you know which one to use?

### 1. Greedy Algorithms — "Take the Best Bite Right Now, Never Look Back"
- **Rule:** At every step, make the choice that looks best *right this second* without reconsidering earlier choices.
- **Pros:** Super simple, fast (`O(n log n)` or `O(n)`), low memory.
- **Danger:** Greedy is **WRONG** unless the problem satisfies the **Greedy Choice Property**!

#### Classic Greedy Example: Activity Selection (Max Non-Overlapping Meetings)
Given meetings with `(start, end)` times, pick the **maximum number of meetings** one room can host!
- **Trap:** Picking the *earliest start* or *shortest duration* FAILS!
- **Greedy Truth:** Always sort by **EARLIEST FINISH TIME**! Finishing early frees the room as soon as possible for remaining meetings!
```python
def max_activities(intervals):
    # intervals = [(start, end), ...]
    intervals.sort(key=lambda x: x[1])   # Sort by finish time ascending
    chosen = []
    last_end = float("-inf")
    for start, end in intervals:
        if start >= last_end:            # Does not overlap with last chosen meeting!
            chosen.append((start, end))
            last_end = end
    return chosen
```

#### Classic Counterexample Where Greedy FAILS: Coin Change
Suppose coins are `[1, 3, 4]` and you must make **`6`** with minimum coins:
- **Greedy** grabs biggest coin `4` -> remaining `2` -> `1 + 1` -> **`3` coins (`4+1+1`)**.
- **Optimal answer:** **`2` coins (`3 + 3`)**! Greedy failed because `4` blocked `3 + 3`!

---

### 2. Dynamic Programming (DP) — "Remember Past Subproblems So You Never Recompute"
Whenever Greedy fails because choices interact, use **Dynamic Programming**!
DP works when a problem has **2 properties**:
1. **Optimal Substructure:** Optimal answer to big problem builds from optimal answers to smaller subproblems.
2. **Overlapping Subproblems:** The same smaller subproblems appear again and again (like `fib(3)` in `fib(5)`!).

#### Two Ways to Write ANY DP Solution
1. **Top-Down (Memoization):** Write natural recursion + add a dictionary/array `memo` to cache answers.
2. **Bottom-Up (Tabulation):** Fill an array `dp[0..n]` iteratively from smallest subproblem up to `n` (zero recursion limit risk!).

#### Example 1: Fibonacci (`O(2^n)` -> `O(n)` time, `O(n)` or `O(1)` space)
```python
# Top-Down Memoization
def fib_memo(n, memo=None):
    if memo is None:
        memo = {}
    if n <= 1:
        return n
    if n in memo:
        return memo[n]
    memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]

# Bottom-Up Tabulation (O(1) space!)
def fib_tab(n):
    if n <= 1:
        return n
    prev2, prev1 = 0, 1
    for _ in range(2, n + 1):
        prev2, prev1 = prev1, prev1 + prev2
    return prev1
```

#### Example 2: Coin Change — Minimum Coins (Fixing Greedy's Failure!)
Let `dp[x]` = minimum coins needed to make amount `x`.
Initialize `dp[0] = 0`, and all `dp[1..amount] = infinity`.
For every amount `x` from `1` to `amount`, try every coin `c <= x`:
`dp[x] = min(dp[x], 1 + dp[x - c])`

**Dry Run for `coins = [1, 3, 4]`, `amount = 6`:**
- `dp[0] = 0`
- `dp[1] = 1 + dp[0] = 1` (coin `1`)
- `dp[2] = 1 + dp[1] = 2` (coins `1+1`)
- `dp[3] = min(1+dp[2]=3, 1+dp[0]=1) = 1` (coin `3`)
- `dp[4] = min(1+dp[3]=2, 1+dp[1]=2, 1+dp[0]=1) = 1` (coin `4`)
- `dp[5] = min(1+dp[4]=2, 1+dp[2]=3, 1+dp[1]=2) = 2` (`4+1`)
- `dp[6] = min(1+dp[5]=3, 1+dp[3]=2, 1+dp[2]=3) =` **`2`** (`3+3`)!

```python
def coin_change_min(coins, amount):
    INF = float("inf")
    dp = [INF] * (amount + 1)
    dp[0] = 0
    for x in range(1, amount + 1):
        for c in coins:
            if x - c >= 0:
                dp[x] = min(dp[x], 1 + dp[x - c])
    return dp[amount] if dp[amount] != INF else -1
```
- **Time:** `O(amount * len(coins))` | **Space:** `O(amount)`.

#### Example 3: 0/1 Knapsack vs. Fractional Knapsack (Classic Exam Question!)
- **Fractional Knapsack** (gold dust—you can take `0.5` of an item): **Greedy works!** Sort by `value / weight` ratio descending and take as much as fits.
- **0/1 Knapsack** (laptops/bars—must take whole item `1` or leave it `0`): **Greedy FAILS!** Must use **DP**: `dp[i][w] = max(skip item i, value[i] + dp[i-1][w - weight[i]])`.

---

## 5. Viva Quick-Fire Questions (Modules 2 & 6)
1. **Q:** *Why can't you run Binary Search on a Linked List in `O(log n)`?*  
   **A:** Binary search needs `O(1)` jumping to `mid`. A linked list requires walking `O(n)` steps just to reach `mid`!
2. **Q:** *Between Merge Sort and Quick Sort, both are `O(n log n)` average—which does Python/C++ use and why?*  
   **A:** Quick Sort uses `O(1)` auxiliary array space (in-place) and has awesome CPU cache locality because it scans contiguous memory, beating Merge Sort in practice (unless worst-case `O(n log n)` or stability is strictly required; Python's `Timsort` combines Merge + Insertion Sort for stability!).
3. **Q:** *Why does ISAM need a sequential data file plus an index?*  
   **A:** The index allows `O(log n)` jumping to the right disk block without scanning the whole file, while the sequential layout keeps range scans fast.
4. **Q:** *Memoization vs. Tabulation — what is the difference?*  
   **A:** Memoization is Top-Down (recursive + cache, computes only needed states); Tabulation is Bottom-Up (iterative table from `0..n`, avoids recursion stack overflow).
