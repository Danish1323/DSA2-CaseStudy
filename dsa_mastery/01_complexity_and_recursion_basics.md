# Guide 01: Algorithm Basics, Asymptotic Complexity & Recursion (Zero to Pro)
**Covers: DSA-1 Module 1 (100% of Topics)**

---

## 1. Introduction to Algorithms

### What Is an Algorithm? (Plain English)
An **algorithm** is simply a clear, step-by-step recipe for turning **inputs** into **outputs** and stopping when finished. Making tea is an algorithm:
1. Boil water.
2. Add tea leaves and sugar.
3. Wait 2 minutes.
4. Strain into a cup and stop.

### The 5 Mandatory Characteristics of Every Algorithm (Viva Favorite!)
Examiners ask this word-for-word in DSA-1 vivas:
1. **Input:** Accepts zero or more well-defined inputs (e.g., an array `nums` and a `target`).
2. **Output:** Produces at least one well-defined result (e.g., index `3` or `-1`).
3. **Definiteness:** Every step must be crystal clear and unambiguous—no vague instructions like *"pick a good number somehow"*.
4. **Finiteness:** It MUST terminate after a finite number of steps. An infinite `while True:` loop is NOT an algorithm!
5. **Effectiveness:** Each step must be simple and basic enough that it can actually be executed on paper or by a computer in finite time.

### Why Algorithms Matter (Real Numbers!)
Suppose you have a phonebook with **`1,000,000` names** sorted alphabetically:
- **Algorithm A (Check every name from page 1):** Up to `1,000,000` checks.
- **Algorithm B (Open to the middle, eliminate half each time):** At most **`20` checks** (`2^20 = 1,048,576`)!
That is a **50,000× speedup**—not from buying a faster computer, purely from choosing a smarter algorithm!

---

## 2. Algorithm Efficiency: Time vs. Space Complexity

### Why Don't We Measure Speed in Seconds Only?
If your program runs in `0.2 seconds` on a brand-new MacBook and `1.5 seconds` on a 10-year-old laptop, did the algorithm change? **No!** Seconds depend on CPU speed, background apps, and programming language.

So Computer Scientists measure **how the number of basic operations grows** as the input size **`n`** grows!
- **Time Complexity:** How many primitive steps (comparisons, additions, array reads) the algorithm runs as a function of `n`.
- **Space Complexity:** How much **extra** memory (RAM) the algorithm allocates while running—such as helper arrays, hash maps, stacks, or recursive call frames—beyond the input itself (that extra space is called **auxiliary space**).

### Best Case, Average Case, and Worst Case
Imagine searching for a key inside an unsorted array of `n` boxes:
- **Best Case:** It's in the **very first box** (`arr[0]`) -> **`1` step**.
- **Worst Case:** It's in the **last box** or **not there at all** -> **`n` steps**. (This is what engineers care about most because it gives a **guarantee**!)
- **Average Case:** On average across random positions, it's halfway through -> **`n / 2` steps** (which grows linearly with `n`).

---

## 3. Asymptotic Notations (`O`, `Omega`, `Theta`) — Zero-Confusion Explanation

When `n = 1,000,000`, compare two formulas for steps taken:
- Formula 1: `3 * n^2 + 50 * n + 100`
- Formula 2: `n^2`
At `n = 1,000,000`:
- `n^2 = 1,000,000,000,000` (1 trillion!)
- `50 * n = 50,000,000` (0.005% of 1 trillion—tiny!)
- `100` (completely invisible!)

**Asymptotic Analysis** drops small lower-order terms (`50n + 100`) and constant multipliers (`3`) so we focus strictly on the **growth curve** (`n^2`)!

### The Three Notations
```text
Steps
  ^      /  <-- Big-O (Upper Bound: "Never slower than this")
  |     /
  |    *    <-- Actual Algorithm Runtime
  |   /
  |  /      <-- Big-Omega (Lower Bound: "Never faster than this")
  +-------------> Input Size (n)
```

1. **Big-O (`O(g(n))`) — Upper Bound ("At Most"):**
   - Formal intuition: `f(n) <= c * g(n)` for all large `n >= n0` (for some positive constants `c, n0`).
   - Meaning: *"My algorithm will NEVER take worse than roughly `g(n)` steps."*
   - **Used 95% of the time** for worst-case guarantees (e.g., *"Quick Sort is `O(n^2)` worst case"*).
   - *(Note: Technically, if something takes `n` steps, saying it is `O(n^2)` is mathematically true because `n <= n^2`, though we always state the tightest useful Big-O!)*
2. **Big-Omega (`Omega(g(n))`) — Lower Bound ("At Least"):**
   - Formal intuition: `f(n) >= c * g(n)` for all large `n >= n0`.
   - Meaning: *"My algorithm takes AT LEAST roughly `g(n)` steps."*
   - Example: Any comparison-based sorting algorithm takes `Omega(n log n)` comparisons in the worst case; printing an array takes `Omega(n)` because you must touch every item.
3. **Big-Theta (`Theta(g(n))`) — Tight Bound ("Exact Growth Rate"):**
   - Formal intuition: `c1 * g(n) <= f(n) <= c2 * g(n)` for all large `n >= n0` (sandwiched between BOTH upper and lower bounds!).
   - Meaning: *"My algorithm grows strictly at rate `g(n)`."*
   - Example: Merge Sort ALWAYS splits and merges every level, taking `Theta(n log n)` in best, average, AND worst cases!

---

## 4. The 6 Common Complexity Classes (Know These Cold!)

Suppose a computer performs **1,000,000 (`10^6`) operations per second**. Look how fast each class explodes as `n` grows:

| Complexity | Name | Everyday Example | `n = 10` | `n = 1,000` | `n = 1,000,000` |
|---|---|---|---:|---:|---:|
| **`O(1)`** | **Constant** | Reading `arr[5]`, `stack.pop()`, Hash lookup | `1` op (instant) | `1` op (instant) | `1` op (instant) |
| **`O(log n)`** | **Logarithmic** | Binary Search, balanced BST lookup | `~3` ops | `~10` ops | `~20` ops (instant!) |
| **`O(n)`** | **Linear** | Finding max in array, Flood Fill (`K` cells) | `10` ops | `1,000` ops | `1,000,000` ops (~1 sec) |
| **`O(n log n)`** | **Linearithmic** | Merge Sort, Heap Sort, Quick Sort (avg) | `~33` ops | `~10,000` ops | `~20,000,000` ops (~20 sec) |
| **`O(n^2)`** | **Quadratic** | Bubble/Selection/Insertion Sort, nested loops | `100` ops | `1,000,000` ops | `10^12` ops (**~11.5 DAYS!**) |
| **`O(2^n)`** | **Exponential** | Naive recursive Fibonacci, trying all subsets | `1,024` ops | `10^301` ops (**Universe ends first!**) | Impossible |

### What Is `log n` for Someone With Zero Math Memory?
Don't fear logarithms! In DSA, `log2(n)` simply answers one question:
> **"How many times can I cut `n` in HALF until I get down to `1`?"**
- `16 -> 8 -> 4 -> 2 -> 1` (4 cuts) -> `log2(16) = 4`.
- `1,024` cut in half 10 times = `1` -> `log2(1024) = 10`.
- `1,000,000` cut in half 20 times ≈ `1` -> `log2(1,000,000) ≈ 20`.
That's why **`O(log n)` is almost as fast as `O(1)`**!

---

## 5. How to Calculate Big-O of Any Loop or Function (Step-by-Step Rules)

### Rule 1: Drop Constants & Lower-Order Terms
- `O(5)` -> `O(1)`
- `O(3n + 100)` -> `O(n)`
- `O(2n^2 + 50n + 7)` -> `O(n^2)`

### Rule 2: Sequential Blocks Add (`+`)
```python
for i in range(n):     # O(n)
    print(i)
for j in range(n * n): # O(n^2)
    print(j)
# Total = O(n + n^2) = O(n^2)  (the bigger term dominates!)
```

### Rule 3: Nested Loops Multiply (`*`)
```python
for i in range(n):         # Runs n times
    for j in range(n):     # Runs n times for EACH i
        count += 1         # O(1)
# Total = n * n = O(n^2)
```
**Classic Exam Trick 1 — Triangular Nested Loop:**
```python
for i in range(n):
    for j in range(i):     # j goes 0..i-1 (NOT 0..n-1!)
        count += 1
```
Count total executions: `0 + 1 + 2 + ... + (n - 1) = n(n - 1) / 2 = 0.5*n^2 - 0.5*n`. Dropping constants & lower terms -> **STILL `O(n^2)`!**

**Classic Exam Trick 2 — Different Input Variables (`n` and `m`):**
```python
for r in range(rows):      # R times
    for c in range(cols):  # C times
        grid[r][c] = 0
```
Wait—don't blindly write `O(n^2)`! There are TWO separate dimensions `R` and `C`, so complexity is **`O(R * C)`**!

### Rule 4: Halving / Doubling Loops Are `O(log n)`
```python
i = 1
while i < n:
    print(i)
    i = i * 2   # 1, 2, 4, 8, 16, ..., n -> takes log2(n) steps!
```
**Nested `O(n)` + `O(log n)`:**
```python
for i in range(n):     # n times
    j = 1
    while j < n:       # log2(n) times
        j *= 2
# Total = O(n log n)
```

### Rule 5: Beware Hidden Python Built-In Costs!
Beginners think every 1-line Python statement is `O(1)`. **FALSE!**
- `x in my_list` -> **`O(n)`** (scans list from left to right!).
- `x in my_set` or `x in my_dict` -> **`O(1)` average** (uses hashing!).
- `my_list.pop()` -> **`O(1)`** (removes from end).
- `my_list.pop(0)` or `my_list.insert(0, x)` -> **`O(n)`** (shifts every item!).
- `arr[L:R]` (slicing) -> **`O(R - L)`** (copies all sliced elements!).
- `sorted(arr)` -> **`O(n log n)`** time, `O(n)` space.
- `s += "a"` inside a loop of `n` steps -> **`O(n^2)`** in many cases because strings are immutable and copied; prefer `"".join(parts)` which is **`O(n)`**!

---

## 6. Time vs. Space Trade-Offs (Pro Design Mindset)

Almost every great optimization trades **Space** to buy **Time**, or vice versa:

| Problem | Low-Space / Slow Approach | Higher-Space / Fast Approach |
|---|---|---|
| **Two Sum (unsorted)** | Nested loop: `O(n^2)` time, **`O(1)` space** | Hash Map (`seen`): **`O(n)` time**, `O(n)` space |
| **Range Sum Queries (`Q` times)** | Loop `L..R` each time: `O(Q * n)` time, **`O(1)` space** | Prefix Sum array: **`O(n + Q)` time**, `O(n)` space |
| **Fibonacci `fib(n)`** | Naive recursion: `O(2^n)` time, `O(n)` space | DP Array: **`O(n)` time**, `O(n)` space *(or `O(1)` with 2 vars!)* |
| **Flood Fill (`600x600` Uniform)** | Iterative DFS (`list` stack): `1,177 ms`, **`21.8 MB`** | Iterative BFS (`deque`): **`805 ms`, `2.9 MB`**; Scanline: **`82 ms`, `2.8 MB`** |

---

## 7. Recursion From Absolute Zero

### What Is Recursion?
A function calling **itself** on a **smaller version of the same problem** until it hits a trivial stopping condition.

Think of Russian nesting dolls:
1. Open the big doll -> is it the tiniest solid doll inside?
   - **YES (Base Case):** Stop opening!
   - **NO (Recursive Case):** Open the smaller doll inside (repeat the same rule!).

### Anatomy of Every Valid Recursive Function
```python
def countdown(n):
    if n == 0:             # 1. BASE CASE: stops recursion! Without this -> infinite crash!
        print("Blastoff!")
        return
    print(n)               # 2. WORK
    countdown(n - 1)       # 3. RECURSIVE STEP: MUST move strictly closer to the base case!
```

### Visualizing the Call Stack Frame-by-Frame (`factorial(4)`)
```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
```
Let's trace what Python's **Call Stack** actually holds in RAM:
```text
1. Call factorial(4) -> pauses at `4 * ???`, waits for factorial(3)
   2. Call factorial(3) -> pauses at `3 * ???`, waits for factorial(2)
      3. Call factorial(2) -> pauses at `2 * ???`, waits for factorial(1)
         4. Call factorial(1) -> BASE CASE! Returns 1
      3. Resumes factorial(2): 2 * 1 = 2 -> Returns 2
   2. Resumes factorial(3): 3 * 2 = 6 -> Returns 6
1. Resumes factorial(4): 4 * 6 = 24 -> Returns 24
```
- **Time Complexity:** `4` calls -> **`O(n)`**.
- **Space Complexity:** At step 4, **all 4 frames sit on the Call Stack simultaneously** -> **`O(n)` stack space**!
- *(Compare with an iterative `for` loop computing `factorial(n)`: `O(n)` time, **`O(1)` space** and zero `RecursionError` risk!)*

### Recursive Example 2: Power Function (`O(n)` vs Fast Exponentiation `O(log n)`)
- **Slow (`O(n)`):** `power(x, n) = x * power(x, n - 1)` -> `n` multiplications.
- **Pro (`O(log n)` — Binary Exponentiation):** Notice `2^8 = (2^4) * (2^4)`! Compute `half = power_fast(x, n // 2)` **once**, square it!
```python
def power_fast(x, n):
    if n == 0:
        return 1
    half = power_fast(x, n // 2)
    if n % 2 == 0:
        return half * half
    else:
        return x * half * half
```
Because `n` halves every call, `power_fast(2, 1000000)` needs only **~20 calls** instead of 1,000,000!

### Recursive Example 3: Why Naive `fib(n)` Is `O(2^n)` (The Recursion Tree!)
```python
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)
```
Draw the call tree for `fib(5)`:
```text
                    fib(5)
                 /          \
            fib(4)          fib(3)      <-- fib(3) computed AGAIN!
           /      \        /      \
       fib(3)   fib(2)  fib(2)   fib(1) <-- fib(2) computed 3 times!
       /    \
   fib(2)  fib(1)
```
Every level roughly **doubles** the number of calls (`1 + 2 + 4 + 8 + ... + 2^n`), giving **`O(2^n)` time**! Look how fast that explodes: `fib(50)` makes over `1,000,000,000,000,000` calls!
*(And notice **Space Complexity** of `fib(n)` is **`O(n)`**, NOT `O(2^n)`! Why? Because Python finishes the entire left branch before exploring the right branch, so the call stack is at most `n` frames deep at any moment!)*

---

## 8. Viva Quick-Fire Questions (Module 1)

1. **Q:** *Name the 5 characteristics of an algorithm.*  
   **A:** Input, Output, Definiteness, Finiteness, Effectiveness.
2. **Q:** *What is the space complexity of naive recursive `fib(n)` and why isn't it `O(2^n)`?*  
   **A:** Time is `O(2^n)`, but Space is **`O(n)`** because only one path from root to leaf (`depth <= n`) stays on the call stack at any instant; finished frames are popped before starting the sibling branch.
3. **Q:** *Why is `for i in range(n): for j in range(i):` still `O(n^2)` even though the inner loop shrinks?*  
   **A:** The total iterations are `0 + 1 + ... + (n-1) = n(n-1)/2 = 0.5*n^2 - 0.5*n`. Big-O drops constant `0.5` and lower term `-0.5n`, leaving `O(n^2)`.
4. **Q:** *Give an example where `O(1)` time isn't actually possible, or where `O(n^2)` beats `O(n log n)`.*  
   **A:** For tiny inputs (e.g., `n < 16`), Insertion Sort (`O(n^2)`) often beats Merge Sort (`O(n log n)`) because it has zero recursion/allocation overhead—Python's own `Timsort` uses Insertion Sort on small chunks for this exact reason!
5. **Q:** *Why do we prefer iterative loops over deep recursion in Python?*  
   **A:** Python lacks tail-call optimization and enforces a `1,000`-frame call-stack limit (`RecursionError`). Iterative loops keep only 1 stack frame and scale safely using heap memory.
