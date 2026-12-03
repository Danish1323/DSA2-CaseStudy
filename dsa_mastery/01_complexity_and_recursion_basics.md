# Guide 01: Algorithm Basics, Complexity Analysis & Recursion
**Covers: DSA-1 Module 1**

---

## 1. What Is an Algorithm? (Basics & 5 Characteristics)
An **algorithm** is a finite, step-by-step recipe to solve a problem.
Every valid algorithm must have **5 characteristics** (classic viva question!):
1. **Input:** Zero or more well-defined inputs.
2. **Output:** At least one clear output.
3. **Definiteness:** Every step is clear and unambiguous.
4. **Finiteness:** It must terminate after a finite number of steps (never loop forever).
5. **Effectiveness:** Each step is basic enough to be carried out.

**Why do we analyze efficiency?** Two correct programs can differ massively in speed! Finding a word in a 1,000,000-word dictionary takes 1,000,000 checks with Linear Search vs. only ~20 checks with Binary Search.

---

## 2. Time Complexity vs. Space Complexity
- **Time Complexity:** How the number of basic operations grows as input size `n` grows. (We count *operations*, NOT seconds, because seconds depend on CPU speed!)
- **Space Complexity:** Extra memory your algorithm allocates beyond the input (variables, arrays, stacks, recursion call frames).
- **Time–Space Trade-off:** Often you can trade extra memory for faster speed (e.g., **Hash Tables** or **Prefix Sum** arrays use `O(n)` extra space to make queries `O(1)` fast) or trade speed for tiny memory (e.g., **Binary Search** uses `O(1)` space, **Iterative BFS** vs **DFS**).

---

## 3. Asymptotic Notations (`O`, `Theta`, `Omega`)
Instead of exact formulas like `3n^2 + 5n + 2`, we look at the **dominant term** as `n` becomes huge:
- **Big-O (`O(g(n))`) — Upper Bound (Worst Case):** "At most this slow." E.g., Linear Search is `O(n)` because even if the target is at the very end (or missing), it takes at most `n` checks.
- **Big-Omega (`Omega(g(n))`) — Lower Bound (Best Case):** "At least this fast." E.g., Linear Search is `Omega(1)` if the target is at index `0`.
- **Big-Theta (`Theta(g(n))`) — Tight Bound (Exact Rate):** When upper and lower bounds match. E.g., summing all elements of an array always visits every element -> `Theta(n)`.

---

## 4. Common Complexity Functions (Fastest to Slowest)

| Complexity | Name | Example | `n = 1,000` Ops |
|---|---|---|---:|
| `O(1)` | Constant | Accessing `arr[5]`, `stack.pop()`, Hash lookup | `1` |
| `O(log n)` | Logarithmic | Binary Search, balanced BST search | `~10` |
| `O(n)` | Linear | Linear Search, Kadane's, Flood Fill on `n` cells | `1,000` |
| `O(n log n)` | Linearithmic | Merge Sort, Quick Sort (avg), Heap Sort | `~10,000` |
| `O(n^2)` | Quadratic | Bubble/Selection/Insertion Sort, nested loops | `1,000,000` |
| `O(2^n)` | Exponential | Naive recursive Fibonacci, subsets | `10^301` (impossible!) |

---

## 5. How to Calculate Complexity (4 Golden Rules)

1. **Simple statements / `if` checks -> `O(1)`**
2. **Single loop (`for i in range(n):`) -> `O(n)`**
3. **Nested loops (`for i in range(n): for j in range(n):`) -> Multiply: `O(n * n) = O(n^2)`**
   - *Trap:* What if `j` runs `0..i` (triangle loop: `1 + 2 + ... + n`)? Sum is `n(n+1)/2` -> STILL `O(n^2)`!
4. **Loop that halves (`n = n // 2` each step) -> `O(log n)`**

### Calculating Recursion Complexity
A recursive function has:
- **Base case:** Stops recursion (prevents infinite calls!).
- **Recursive case:** Calls itself on a smaller subproblem.

Example 1 — Linear Recursion (`O(n)` time, `O(n)` call-stack space):
```python
def factorial(n):
    if n <= 1:          # Base case
        return 1
    return n * factorial(n - 1)  # n calls deep -> O(n) time, O(n) stack space
```
Example 2 — Branching Recursion (`O(2^n)` time, `O(n)` stack space):
```python
def fib_slow(n):
    if n <= 1:
        return n
    return fib_slow(n - 1) + fib_slow(n - 2)  # Each call splits into 2!
```
*(In Guide 02, we'll see how **Dynamic Programming** shrinks `fib_slow` from `O(2^n)` down to `O(n)`!)*

---

## 6. Viva Quick-Fire Questions
1. **Q:** *Why do we ignore constants like `2n` and write `O(n)`?*  
   **A:** Asymptotic analysis measures growth *rate* as `n -> infinity`, independent of hardware or compiler constants.
2. **Q:** *What is the difference between `O(n)` and `Theta(n)`?*  
   **A:** `O(n)` is an upper bound ("never worse than linear"), while `Theta(n)` is a tight bound ("both upper and lower bounded by linear").
3. **Q:** *What happens if a recursive function has no base case (or goes too deep)?*  
   **A:** The call stack fills up and Python raises `RecursionError` (stack overflow) — the exact bug our Case Study No. 124 solves!
