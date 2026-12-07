# Guide 03: Array Basics & Array Optimization Techniques (Zero to Pro)
**Covers: DSA-1 Module 3 (Arrays) & DSA-2 Module 1 (Array Optimization Techniques)**

---

## 0. Array Fundamentals (From Scratch)
An **Array** stores items in **side-by-side (contiguous) memory slots**.
Because slot `i` lives at memory address `start_address + i * item_size`:
- **Read / Update `arr[i]`:** **`O(1)`** instant math!
- **Insert / Delete at end (`append` / `pop`):** **`O(1)` amortized**.
- **Insert / Delete at index `0` or middle:** **`O(n)`** because every item after index `i` must physically shift by 1 slot!
- **Traversal (`for x in arr`):** **`O(n)`**.

### Why Do We Need Array Optimization Techniques?
When beginners solve subarray or pair problems, they naturally write **two nested loops (`O(n^2)`)**:
- For `n = 100,000`, `n^2 = 10,000,000,000` (10 billion ops -> Time Limit Exceeded!).
The 5 techniques in this module eliminate the inner loop and shrink **`O(n^2)` -> `O(n)`**!

---

## 1. Two-Pointer Technique

### Core Idea
Instead of checking every pair `(i, j)` with two loops (`O(n^2)`), place **two index variables** (`left` and `right`, or `slow` and `fast`) and move them **monotonically** (each pointer only walks forward/inward, never backwards!). Because each pointer crosses at most `n` elements total, time is **`O(n)`** and extra space is **`O(1)`**!

### Pattern A: Opposite Ends (`left = 0, right = n - 1`)

#### Problem 1: Two Sum II (Sorted Array)
Given a **sorted** array `nums` and `target`, find indices `[left, right]` such that `nums[left] + nums[right] == target`.
- **Why brute force fails:** Checking all `(i, j)` pairs takes `O(n^2)`.
- **Smart insight:** Because `nums` is sorted:
  - Current sum `s = nums[left] + nums[right]`.
  - If `s < target`: `nums[left]` is too small to pair even with the largest number `nums[right]`! Throw `nums[left]` away -> `left += 1`.
  - If `s > target`: `nums[right]` is too big even with the smallest number `nums[left]`! Throw `nums[right]` away -> `right -= 1`.

**Dry Run:** `nums = [2, 7, 11, 15]`, `target = 9`
1. `left=0 (2), right=3 (15)`: `2 + 15 = 17 > 9` -> `right = 2`.
2. `left=0 (2), right=2 (11)`: `2 + 11 = 13 > 9` -> `right = 1`.
3. `left=0 (2), right=1 (7)`: `2 + 7 = 9 == 9` -> **Return `[0, 1]`!**

```python
def two_sum_sorted(nums, target):
    left = 0
    right = len(nums) - 1
    while left < right:                     # Strict < because we need TWO distinct indices!
        current_sum = nums[left] + nums[right]
        if current_sum == target:
            return [left, right]
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    return []
```
*(Wait: what if the array is **NOT sorted**? Then Two-Pointer doesn't work—use a **Hash Map** in `O(n)` time, `O(n)` space! See Guide 07.)*

#### Problem 2: Container With Most Water (`O(n)` time, `O(1)` space)
Given vertical wall heights `height[0..n-1]`, pick two walls `(left, right)` that trap the most water:
$$\text{Area} = \min(\text{height}[left], \text{height}[right]) \times (right - left)$$
- **Key Proof:** As `left` and `right` move inward, `width = right - left` **shrinks**. The ONLY way to ever beat our current area with a narrower width is to find a **taller `min` height**! Moving the *taller* wall inward can NEVER increase `min(left, right)` (it stays capped by the shorter wall!). So **always move the shorter wall inward**!
```python
def max_area(height):
    left = 0
    right = len(height) - 1
    best_area = 0
    while left < right:
        width = right - left
        h = min(height[left], height[right])
        best_area = max(best_area, h * width)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return best_area
```

---

### Pattern B: Same-Direction Two Pointers (`slow` & `fast`)

#### Problem 3: Remove Duplicates from Sorted Array In-Place (`O(n)` time, `O(1)` space)
Keep unique elements packed at the front of `nums` without allocating a new list!
- `write` (`slow`): points to the next position to write a newly discovered unique value.
- `read` (`fast`): scans every element left-to-right.
**Dry Run:** `nums = [1, 1, 2, 2, 3]`
- Start: `write = 1` (`nums[0]=1` is always unique!).
- `read=1 (1)`: equals `nums[write-1]` (`1`) -> duplicate, skip!
- `read=2 (2)`: `2 != 1` -> `nums[1] = 2`, `write = 2`. Array front: `[1, 2, ...]`
- `read=3 (2)`: equals `nums[1]` (`2`) -> skip!
- `read=4 (3)`: `3 != 2` -> `nums[2] = 3`, `write = 3`. Array front: **`[1, 2, 3, ...]`**, return **`3`** unique items!
```python
def remove_duplicates(nums):
    if not nums:
        return 0
    write = 1
    for read in range(1, len(nums)):
        if nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write
```

---

## 2. Sliding Window Technique

### Core Idea
A **window** is a contiguous slice `[left..right]` moving across an array or string.
- **Brute Force:** Recompute every window from scratch -> `O(n * k)` or `O(n^2)`.
- **Sliding Window:** Keep a running state of the window. When `right` advances by 1, **add 1 new item**; when `left` advances by 1, **remove 1 old item**! Both `left` and `right` only move forward -> **`O(n)` total**!

### A. Fixed-Size Window: Maximum Sum Subarray of Size `k`
**Analogy:** A train with `k = 3` cars rolling along track `[2, 1, 5, 1, 3, 2]`:
- Cars at `[2, 1, 5]`: sum = `8`.
- Train rolls 1 step right to `[1, 5, 1]`: don't re-add `1 + 5`! Just take `8 + 1 (entering) - 2 (leaving) = 7`!
- Next `[5, 1, 3]`: `7 + 3 - 1 = 9`!
```python
def max_sum_subarray_k(nums, k):
    if len(nums) < k or k <= 0:
        return 0
    window_sum = sum(nums[:k])
    best_sum = window_sum
    for right in range(k, len(nums)):
        window_sum += nums[right] - nums[right - k]   # Add incoming, drop outgoing!
        best_sum = max(best_sum, window_sum)
    return best_sum
```
- **Time:** `O(n)` | **Space:** `O(1)`.

### B. Variable-Size Window: Longest Substring Without Repeating Characters
*(Note from `DSA-2 Syllabus 1.png`: listed under Sliding Window / Prefix topics—this is the classic Variable Sliding Window problem!)*

**How Variable Window Works (Expand–Shrink Template):**
1. Move `right` forward to **expand** the window and include `s[right]`.
2. While the window breaks the rule (contains a duplicate character), shrink from the left (`left += 1`) until valid again!
3. Update `best_len = max(best_len, right - left + 1)`.

**Dry Run on `s = "abcabcbb"`:**
| `right` | `ch` | `last_seen` before | Action on `left` | Window `s[left..right]` | `best_len` |
|---:|---|---|---|---|---:|
| `0` | `'a'` | `{}` | `left = 0` | `"a"` | `1` |
| `1` | `'b'` | `{'a':0}` | `left = 0` | `"ab"` | `2` |
| `2` | `'c'` | `{'a':0, 'b':1}` | `left = 0` | `"abc"` | `3` |
| `3` | `'a'` | `'a'` at `0 >= left(0)`! | **Jump `left = 0 + 1 = 1`** | `"bca"` | `3` |
| `4` | `'b'` | `'b'` at `1 >= left(1)`! | **Jump `left = 1 + 1 = 2`** | `"cab"` | `3` |
| `5` | `'c'` | `'c'` at `2 >= left(2)`! | **Jump `left = 2 + 1 = 3`** | `"abc"` | `3` |
| `6` | `'b'` | `'b'` at `4 >= left(3)`! | **Jump `left = 4 + 1 = 5`** | `"cb"` | `3` |
| `7` | `'b'` | `'b'` at `6 >= left(5)`! | **Jump `left = 6 + 1 = 7`** | `"b"` | **`3`** |

*Crucial check:* Why `and last_seen[ch] >= left`? Suppose `s = "abba"`. At index 3 (`'a'`), `left` is already at `2` (past the old `'a'` at `0`). Without checking `>= left`, `left` would jump **backward** to `1`—a classic bug!
```python
def longest_unique_substring(s):
    last_seen = {}      # Maps char -> most recent index
    left = 0
    best_len = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best_len = max(best_len, right - left + 1)
    return best_len
```
- **Time:** `O(n)` | **Space:** `O(min(n, alphabet_size))`.

---

## 3. Prefix Sum, Difference Arrays & Suffix Sum

### A. Prefix Sum — Instant `O(1)` Range Sum Queries!
**Problem:** Given `nums = [3, 1, 4, 2, 5]`, answer `100,000` queries asking `sum(L..R)`.
- **Brute Force:** Loop `L..R` per query -> `O(Q * n)` (too slow!).
- **Prefix Sum (`O(n)` precompute, `O(1)` per query):**
  Precompute running totals `prefix` of length `n + 1` with `prefix[0] = 0`:
  ```text
  nums   = [ 3,  1,  4,  2,  5 ]
  prefix = [ 0,  3,  4,  8, 10, 15 ]
             ^   ^   ^   ^   ^   ^
  index:     0   1   2   3   4   5
  ```
  Notice `prefix[i]` = sum of the first `i` elements (`nums[0..i-1]`).
  Then **`sum(L..R) = prefix[R + 1] - prefix[L]`**!
  Let's verify `sum(1..3)` (`1 + 4 + 2 = 7`): `prefix[4] - prefix[1] = 10 - 3 = 7`! Putting `0` at `prefix[0]` avoids special-casing `L == 0`!
```python
def build_prefix_sum(nums):
    prefix = [0] * (len(nums) + 1)
    for i, val in enumerate(nums):
        prefix[i + 1] = prefix[i] + val
    return prefix

def range_sum_query(prefix, left, right):
    return prefix[right + 1] - prefix[left]
```

### B. Difference Array — Instant `O(1)` Range Updates!
**Opposite problem:** Start with `[0, 0, 0, 0, 0]`. Perform `100,000` updates: *"Add `+10` to every element in `[L, R]`"*, then print final array!
- **Smart Trick:** Maintain `diff` of size `n + 1`. To add `+val` to `[L..R]`:
  - `diff[L] += val` *(starts adding `+val` from `L` onward)*
  - `diff[R + 1] -= val` *(cancels it right after `R`!)*
- After all `Q` updates, take **one running prefix sum** over `diff` to get the exact final array in `O(n + Q)`!

**Dry Run** (`n = 5`, add `+10` to `[1..3]`, add `+5` to `[2..4]`):
- Initially `diff = [0, 0, 0, 0, 0, 0]`
- Add `+10` to `[1..3]`: `diff[1] += 10`, `diff[4] -= 10` -> `[0, 10, 0, 0, -10, 0]`
- Add `+5` to `[2..4]`: `diff[2] += 5`, `diff[5] -= 5` -> `[0, 10, 5, 0, -10, -5]`
- Running sum of `diff[0..4]`: `[0, 10, 15, 15, 5]` -> exact answer!
```python
def apply_range_updates(n, updates):
    diff = [0] * (n + 1)
    for left, right, val in updates:
        diff[left] += val
        diff[right + 1] -= val

    result = [0] * n
    running = 0
    for i in range(n):
        running += diff[i]
        result[i] = running
    return result
```

### C. Suffix Sum — Running Totals From the Right!
`suffix[i]` stores the sum of `nums[i..n-1]`.
```python
def build_suffix_sum(nums):
    n = len(nums)
    suffix = [0] * (n + 1)          # suffix[n] = 0
    for i in range(n - 1, -1, -1):  # Walk backward from n-1 down to 0
        suffix[i] = suffix[i + 1] + nums[i]
    return suffix
```
**Classic Application — Find Equilibrium Index** (index `i` where sum strictly to left == sum strictly to right):
If `prefix[i] == suffix[i + 1]`, index `i` is an equilibrium index!

---

## 4. Kadane's Algorithm (Maximum Subarray Sum)

### The Problem
Given an integer array containing **positive AND negative numbers**, find the contiguous non-empty subarray with the **largest possible sum**.
- Example: `nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]` -> Best subarray is `[4, -1, 2, 1]` with sum **`6`**.

### Why Sliding Window Doesn't Work Here
With negative numbers, adding a negative shrinks the sum, yet a huge positive might appear right after it (like `[4, -1, 2, 1]`)—so you don't know when to shrink `left`!

### Kadane's Brilliant Intuition (`O(n)` time, `O(1)` space)
Walk left to right. Suppose `current_sum` is the best subarray ending just before `x`. When you arrive at `x`, ask ONE question:
> **"Does carrying `current_sum` HELP `x`, or is `current_sum` negative baggage that drags `x` down?"**
- If `current_sum < 0`: drop all previous baggage and **start fresh at `x`**!
- Otherwise: **extend** `current_sum + x`!
That simplifies to ONE line: **`current_sum = max(x, current_sum + x)`**!

```python
def kadane_max_subarray(nums):
    current_sum = nums[0]
    best_sum = nums[0]
    for x in nums[1:]:
        current_sum = max(x, current_sum + x)
        best_sum = max(best_sum, current_sum)
    return best_sum
```
*(Notice why we initialize `current_sum = best_sum = nums[0]` instead of `0`! If the whole array is negative like `[-5, -2, -9]`, starting at `0` would wrongly return `0` instead of `-2`!)*

### Pro Variation: Returning the Subarray Indices `[best_start..best_end]`
```python
def kadane_with_indices(nums):
    current_sum = best_sum = nums[0]
    start = best_start = best_end = 0
    for i in range(1, len(nums)):
        if nums[i] > current_sum + nums[i]:
            current_sum = nums[i]
            start = i                  # Started a fresh subarray at index i
        else:
            current_sum += nums[i]
        if current_sum > best_sum:
            best_sum = current_sum
            best_start, best_end = start, i
    return best_sum, best_start, best_end
```

---

## 5. Viva Quick-Fire Questions (DSA-2 Module 1)
1. **Q:** *Why can't Two-Pointer find Two Sum on an unsorted array?*  
   **A:** Moving `left += 1` assumes bigger elements are to the right and smaller to the left. On an unsorted array, use a Hash Map (`O(n)` time, `O(n)` space) or sort first (`O(n log n)`).
2. **Q:** *Compare Sliding Window vs Prefix Sum + Hash Map for subarray sum problems.*  
   **A:** Sliding Window uses `O(1)` space but only works when expanding grows the metric monotonically (e.g., all positive numbers). Prefix Sum + Hash Map works even with **negative numbers** (`O(n)` space).
3. **Q:** *What is a Difference Array used for?*  
   **A:** Performing many `[L, R] += val` range updates in **`O(1)` each**, reconstructing the final array once in `O(n)`.
4. **Q:** *Why must Kadane's initialize `best_sum = nums[0]` instead of `0`?*  
   **A:** Because a non-empty subarray of `[-8, -3, -5]` must return `-3`, not `0`.
