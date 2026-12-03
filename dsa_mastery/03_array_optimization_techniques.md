# Guide 03: Array Optimization Techniques
**Covers: DSA-2 Module 1**

> **Big Picture:** Brute-force array solutions often use nested loops (`O(n^2)`). The 5 techniques in this module turn `O(n^2)` into **`O(n)`**!

---

## Pattern Recognition Cheat-Sheet
- **Sorted array / pair from opposite ends / in-place deduplication?** -> **Two-Pointer**
- **Contiguous subarray or substring of fixed size `k` or satisfying a condition?** -> **Sliding Window**
- **Multiple range sum queries `sum(L..R)` or range updates?** -> **Prefix Sum / Difference Array**
- **Need products/sums to the right of index `i`?** -> **Suffix Sum**
- **Maximum sum of any contiguous subarray (with negatives)?** -> **Kadane's Algorithm**

---

## 1. Two-Pointer Technique

### Problem 1A: Two Sum in a Sorted Array (`O(n)` time, `O(1)` space)
Place `left` at start (`0`) and `right` at end (`n - 1`).
- If `nums[left] + nums[right] == target`: found!
- If sum `< target`: need a bigger number -> `left += 1`.
- If sum `> target`: need a smaller number -> `right -= 1`.
```python
def two_sum_sorted(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        s = nums[left] + nums[right]
        if s == target:
            return [left, right]
        elif s < target:
            left += 1
        else:
            right -= 1
    return []
```

### Problem 1B: Remove Duplicates from Sorted Array (`O(n)` time, `O(1)` space)
Use a **slow** pointer (`write_idx`) for unique positions and a **fast** pointer (`read_idx`) to scan:
```python
def remove_duplicates(nums):
    if not nums:
        return 0
    write_idx = 1
    for read_idx in range(1, len(nums)):
        if nums[read_idx] != nums[write_idx - 1]:
            nums[write_idx] = nums[read_idx]
            write_idx += 1
    return write_idx  # Number of unique elements
```

### Problem 1C: Container With Most Water (`O(n)` time, `O(1)` space)
Water area = `min(height[left], height[right]) * (right - left)`. Always move the **shorter** wall inward (moving the taller wall can only shrink width without ever increasing `min` height!).
```python
def max_area(height):
    left, right = 0, len(height) - 1
    best = 0
    while left < right:
        width = right - left
        best = max(best, min(height[left], height[right]) * width)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return best
```

---

## 2. Sliding Window Technique

### A. Fixed Window: Maximum Sum Subarray of Size `k` (`O(n)` time, `O(1)` space)
Instead of re-summing `k` items every step, **add the incoming right item and subtract the outgoing left item**!
```python
def max_sum_fixed_window(nums, k):
    window_sum = sum(nums[:k])
    best = window_sum
    for right in range(k, len(nums)):
        window_sum += nums[right] - nums[right - k]
        best = max(best, window_sum)
    return best
```

### B. Variable Window: Longest Substring Without Repeating Characters (`O(n)` time, `O(min(n, alphabet))` space)
Expand `right` one character at a time. Whenever `s[right]` is already inside the current window, jump `left` past its previous occurrence!
```python
def length_of_longest_substring(s):
    last_seen = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best
```
**Dry Run** on `"abcabcbb"`:
- `right=0..2` (`"abc"`): `best = 3`.
- `right=3` (`'a'`): `'a'` was at `0 >= left(0)` -> `left = 1`. Window `"bca"`, length `3`.

---

## 3. Prefix Sum, Difference Arrays & Suffix Sum

### Prefix Sum (`O(n)` build, `O(1)` per query!)
`prefix[i]` stores the sum of `nums[0..i-1]` (`prefix[0] = 0`).
Then the sum of any range `[L, R]` (inclusive) is simply:
`sum(L..R) = prefix[R + 1] - prefix[L]`
```python
def build_prefix_sum(nums):
    prefix = [0] * (len(nums) + 1)
    for i, val in enumerate(nums):
        prefix[i + 1] = prefix[i] + val
    return prefix

def range_sum(prefix, left, right):
    return prefix[right + 1] - prefix[left]
```

### Difference Array (`O(1)` range add updates!)
To add `+val` to every element in `[L, R]`:
- `diff[L] += val`
- `if R + 1 < n: diff[R + 1] -= val`
After all updates, taking the **prefix sum of `diff`** reconstructs the final array in `O(n)`.

### Suffix Sum (`O(n)` build)
Same idea from right to left (`suffix[i]` = sum of `nums[i..n-1]`). Classic use: find an **equilibrium index** where `left_sum == right_sum`:
```python
def build_suffix_sum(nums):
    n = len(nums)
    suffix = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suffix[i] = suffix[i + 1] + nums[i]
    return suffix
```

---

## 4. Kadane's Algorithm (Maximum Subarray Sum)
**Time:** `O(n)` | **Space:** `O(1)`

**Intuition:** Walking left to right, at each number `x` ask: *"Is it better to **extend** the previous subarray (`current_sum + x`), or **start fresh** at `x`?"*
If `current_sum` became negative, carrying it forward only hurts—so drop it and restart at `x`!
```python
def max_subarray_kadane(nums):
    current_sum = nums[0]
    best_sum = nums[0]
    for x in nums[1:]:
        current_sum = max(x, current_sum + x)
        best_sum = max(best_sum, current_sum)
    return best_sum
```
**Dry Run** on `[-2, 1, -3, 4, -1, 2, 1, -5, 4]`:
- Start: `curr = -2, best = -2`
- `1`: `max(1, -1) = 1`, `best = 1`
- `-3`: `max(-3, -2) = -2`, `best = 1`
- `4`: `max(4, 2) = 4`, `best = 4`
- `-1, 2, 1`: `curr` goes `3 -> 5 -> 6`, `best = 6` (subarray `[4, -1, 2, 1]`)!

*(Variation: **Circular Max Subarray** = `max(normal_kadane, total_sum - min_subarray_kadane)`, handling the edge case where all numbers are negative.)*

---

## Viva Quick-Fire Questions
1. **Q:** *Why doesn't Two-Pointer work on an unsorted array for Two Sum?*  
   **A:** Moving `left += 1` relies on the array being sorted so the sum is guaranteed to increase. On unsorted data, use a Hash Map (`dict`) instead.
2. **Q:** *When do you use Sliding Window vs Prefix Sum?*  
   **A:** Sliding Window is `O(1)` space and shines when values are non-negative or constraints are monotonic; Prefix Sum + Hash Map handles negative numbers (e.g., "Subarray Sum Equals K").
