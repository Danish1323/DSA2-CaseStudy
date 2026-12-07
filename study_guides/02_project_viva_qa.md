# Case Study No. 124 — Complete Viva Questions & Model Answers (Beginner to Pro)

> **Tip for your Viva:** Examiners test three levels:
> 1. **Basic Understanding:** Do you know what Flood Fill, DFS, BFS, Stack, and Queue are?
> 2. **Code & Project Specifics:** Did you actually read and understand your own code and benchmark numbers?
> 3. **Cross-Questions ("Grill Me"):** What happens if we change X? When does your best algorithm lose?

---

## Level 1: Foundational Questions (Easy — Guaranteed To Be Asked)

### Q1: Explain your project problem statement in simple words.
**Answer:**  
"My case study is **Flood Fill Optimization for Large Images**. Flood fill works like the Paint Bucket tool in MS Paint: you click a starting pixel `(start_row, start_col)` and replace that pixel—plus every connected pixel of the same original color—with a `new_color`.  
The textbook recursive solution works fine on tiny grids, but on large images it overflows the system call stack and crashes with `RecursionError`. So I implemented and benchmarked Recursive DFS (baseline), Iterative DFS (explicit `list` stack), Iterative BFS (`collections.deque` queue), and an optimized Scanline algorithm to compare runtime, peak memory, and robustness."

### Q2: What is the difference between 4-neighbor and 8-neighbor connectivity?
**Answer:**  
"- **4-neighbor connectivity** checks only Up, Down, Left, and Right `(-1,0), (1,0), (0,-1), (0,1)`.  
- **8-neighbor connectivity** also checks the 4 diagonals `(-1,-1), (-1,1), (1,-1), (1,1)`.  
For example, on a `3x3` grid with `1`s only on the diagonal `(0,0), (1,1), (2,2)`, 4-neighbor paints **1** cell, whereas 8-neighbor bridges the diagonals and paints **3** cells."

### Q3: What is the difference between a Stack and a Queue, and which algorithm uses which?
**Answer:**  
"- A **Stack** is **LIFO (Last-In, First-Out)**—like a stack of plates (`append()` and `pop()` in Python). It powers **Iterative DFS**, plunging deep down one path before backtracking.  
- A **Queue** is **FIFO (First-In, First-Out)**—like a ticket line (`append()` and `popleft()` on `collections.deque`). It powers **Iterative BFS**, expanding outward wave-by-wave like ripples in water."

### Q4: Why did you use `collections.deque` instead of a regular Python `list` for BFS?
**Answer:**  
"In a Python `list`, calling `pop(0)` to remove from the front takes **`O(n)` time** because every remaining element has to shift left by one index. For a `600x600` grid (`360,000` pixels), `list.pop(0)` would degrade into quadratic behavior. `collections.deque` is implemented as a doubly-linked block structure, so both `append()` and `popleft()` run in **`O(1)`** time."

### Q5: What happens in your code if `target_color == new_color`? Why check it first?
**Answer:**  
"If the cell is already `new_color` and we didn't return early, DFS and BFS would paint `(r, c)` with `target_color`, look at its neighbors, see the old/painted cells STILL equal `target_color`, and keep revisiting them forever (infinite loop / instant `RecursionError`). So checking `if target_color == new_color: return result, stats` is a critical termination guard."

---

## Level 2: Code Internals & Data Structures (Intermediate)

### Q6: Why does Recursive DFS crash at `50 x 50` in Python? Can't you just increase `sys.setrecursionlimit()`?
**Answer:**  
"Recursive DFS pushes a full Python call frame onto the **call stack** for every cell along the active path. Python's default limit is `1,000` frames, and a `50 x 50` uniform grid has `2,500` cells—exceeding `1,000` immediately.  
Increasing `sys.setrecursionlimit(1_000_000)` is dangerous! Every C/Python stack frame takes hundreds of bytes on the OS process stack (typically limited to 1–8 MB), so raising the limit doesn't fix the real issue—it can cause a hard **Segmentation Fault** that crashes the entire Python interpreter without even a clean exception. Moving to heap memory (`list` or `deque`) is the proper engineering fix."

### Q7: In `iterative_dfs_flood_fill` and `iterative_bfs_flood_fill`, why do you paint `result[nr][nc] = new_color` *before* pushing to the stack/queue instead of *after* popping?
**Answer:**  
"Painting upon discovery prevents **duplicate entries** in the frontier! Suppose cell `A` and cell `B` are both adjacent to an unpainted cell `C`. If we waited until *popping* to paint, both `A` and `B` would inspect `C`, see `target_color`, and push `C` twice. On a large grid, multiple paths create massive duplicate bloat in the stack/queue. Painting immediately acts as an in-place `visited` mark so each reachable cell enters the stack/queue **at most once**."

### Q8: Why does `copy_grid` loop over each row and do `new_grid.append(row[:])` instead of `grid[:]` or `grid.copy()`?
**Answer:**  
"Because `grid` is a **2D list** (a list of row lists). `grid[:]` only makes a **shallow copy** of the outer list—the inner row lists are still shared references with the original input! Copying every `row[:]` inside a loop creates separate inner row lists so the caller's original grid is never mutated."

### Q9: Why does `validate_inputs` check `start_row < 0` when Python supports negative list indices?
**Answer:**  
"In Python, `grid[-1]` doesn't crash—it silently accesses the *last* row! If a caller accidentally passes `(-1, 0)`, Python would silently flood fill the bottom-left corner instead of reporting an out-of-bounds error. Explicitly rejecting `< 0` catches that bug."

### Q10: How does `scanline_flood_fill` work, and what does the `in_span` boolean do?
**Answer:**  
"Scanline pops one seed `(r, c)`, scans left and right to paint the **entire continuous horizontal line** `[left..right]` of matching cells on row `r` at once, and then scans row `r - 1` and row `r + 1` to schedule new seeds.  
`in_span` is a state flag while walking across `r - 1` or `r + 1`: when we enter a run of `target_color` (`in_span == False`), we push **only one seed** for the start of that run and set `in_span = True`. As long as pixels stay `target_color`, we push nothing. If we hit a different color, `in_span` resets to `False` so a separate run later on the same row gets its own seed."

### Q11: Why does `scanline_flood_fill` STILL have `if result[r][c] != target_color: continue` right after `stack.pop()`, AND why does it expand `left - 1` to `right + 1` for 8-neighbor mode?
**Answer:**  
"Two reasons:  
1. **Already-painted skip:** Two branches around a U-shaped obstacle can push two different seeds that end up lying on the *same* horizontal span. When the first seed paints the entire row segment, the second seed turns into `new_color`. Skipping it when popped prevents scanning the same span twice.  
2. **8-neighbor expansion:** Pixel `(r, left)` touches `(r - 1, left - 1)` diagonally, so checking `[max(0, left - 1), min(cols - 1, right + 1)]` guarantees diagonal bridges across adjacent rows are never missed."

---

## Level 3: Benchmark Results & Experimental Insights

### Q12: Walk me through your actual benchmark numbers on `600 x 600` Uniform Region!
**Answer:**  
"On a `600 x 600` uniform grid (`360,000` cells, 5 repeats on macOS arm64 CPython 3.12.12, with `tracemalloc` separated from timing runs):  
- **Recursive DFS:** Crashed (`RecursionError`, already failed at `50 x 50`).  
- **Iterative DFS (`list` stack):** `94.13 ms` mean, `360,000` pushes, `Max Frontier = 179,701`, **`20,405.0 KB`** (`~20.4 MB`) peak heap memory.  
- **Iterative BFS (`deque` queue):** `94.67 ms` mean, `360,000` pushes, `Max Frontier = 600`, **`2,873.9 KB`** (`~2.87 MB`) peak heap memory.  
- **Scanline (Optimized):** **`22.99 ms`** mean, **`600` pushes**, `Max Frontier = 1`, **`2,846.7 KB`** (`~2.85 MB`) peak heap memory (**4.1× faster** than both Iterative BFS and Iterative DFS!)."

### Q13: Iterative DFS (`94.13 ms`) and Iterative BFS (`94.67 ms`) had nearly the same runtime on `600 x 600`—why is Iterative BFS still way better than Iterative DFS on large squares?
**Answer:**  
"Look at **Peak Memory** and **Max Frontier**! Even though both run in ~`94 ms`, Iterative DFS dives deep while piling unvisited lateral neighbors on the stack—reaching **`179,701` stacked tuples** and **`20,405 KB` (~20.4 MB)** of heap memory!  
Iterative BFS clears each Manhattan-distance wave cleanly, capping its queue at **`600` tuples** and **`2,873.9 KB` (~2.87 MB)**—using **7.1× less peak heap memory**!"

### Q14: Does iterative flood fill always use `O(1)` memory?
**Answer:**  
"No! Iterative traversal removes *call-stack depth failure* (`RecursionError`), not heap memory need. On a uniform grid BFS uses `O(N)` frontier memory, and on a pathological maze/fractal or Iterative DFS on a uniform grid, worst-case auxiliary memory is still `O(K)` proportional to the frontier or visited region."

### Q15: Look at your `Small Shape (5x5)` inside `600 x 600` benchmark: why did all 3 iterative methods take `~0.18–0.19 ms` and `~2,847 KB` even though only `25` cells were painted?
**Answer:**  
"Because of `copy_grid(grid)`! Copying a `600 x 600` 2D Python list takes `O(R * C)` time and `~2.85 MB` of memory up front, regardless of whether `K = 25` or `K = 360,000`. This cleanly separates **theoretical traversal complexity `O(K)`** from **observed end-to-end runtime `O(R * C + K)`**."

---

## Level 4: Tricky "Grill-Me" Follow-Up Questions

### Q16: When would Scanline lose its advantage over Iterative BFS?
**Answer:**  
"When horizontal runs have width **`1`** (like a checkerboard or isolated 1-pixel noisy speckles), Scanline cannot amortize push/pop cost across wide horizontal rows, yet still runs extra left/right loops and scans `r - 1` and `r + 1` with `in_span` tracking. Also notice on a tiny `5x5` fill inside a `600x600` grid, BFS/DFS/Scanline all tie at `0.18–0.19 ms` because copying the grid dominates."

### Q17: How did you validate correctness without falling into circular testing ("testing code with itself")?
**Answer:**  
"I wrote an **independent fixed-point verification oracle** in `tests/oracle.py`. It does NOT use recursion, stacks, queues, or scanlines. It starts with `reachable[start] = True` and repeatedly scans the whole grid marking any `target_color` cell touching a `True` cell until a pass makes zero changes (`O((R*C)^2)`). Because its logic is completely independent and trivially verifiable, testing all 4 fast algorithms against it catches subtle bugs like missed diagonal bridges."

### Q18: If you painted a grid in-place WITHOUT copying (`copy_grid`), what would change?
**Answer:**  
"Peak memory on `Small Shape (5x5)` inside `600x600` would drop from `2,846 KB` to near `0 KB` (only `~9–10` tuples in BFS/DFS or `2` in Scanline!), and small-shape runtime would drop from `~0.30 ms` to microseconds. We kept `copy_grid` intentionally so repeated benchmark trials and unit tests never mutate shared grid fixtures."

### Q19: How would you adapt this code for real color photos (e.g., RGB pixels with slight shading differences)?
**Answer:**  
"Instead of exact equality `pixel == target_color`, we would pass a tolerance predicate like `abs(r1-r2) + abs(g1-g2) + abs(b1-b2) <= threshold` AND store a separate `visited` boolean mask (because if a pixel's new color happens to stay within `threshold` of `target_color`, in-place color comparison alone could re-visit it!)."

### Q20: What are your key invariants, and what is your final recommendation + follow-up experiment?
**Answer:**  
"- **Invariants:** (1) Exact connected component replaced; (2) disconnected & non-target cells untouched; (3) finite termination / single paint when `target != new`; (4) input grid never mutated.  
- **Recommendation:** Use **Scanline Flood Fill** by default for large raster segmentation (`~10x–14x` faster on uniform regions), or **Iterative BFS (`deque`)** on ultra-thin diagonal/noisy edges.  
- **Limitation & Follow-Up:** Python nested `list[list[int]]` + `copy_grid` wastes memory (`2.85 MB` at `600x600`). A great follow-up is benchmarking an **in-place 1D `bytearray` / NumPy `uint8` buffer** on `2000 x 2000` real image masks."
