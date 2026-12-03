# Case Study No. 124 — Viva Questions & Model Answers

Use this sheet to answer any question the examiner asks about your **Flood Fill Optimization** project confidently!

---

### Q1: What is the problem statement of your Case Study?
**Answer:**  
"In raster image segmentation, Flood Fill replaces all connected cells matching a starting cell's color with a new color. The standard textbook recursive DFS solution uses the system call stack. On large connected regions—even a 50x50 uniform grid with 2,500 cells—Python's call stack exceeds its 1,000-frame limit and crashes with `RecursionError`. My project implements, verifies, and benchmarks iterative stack (DFS), iterative queue (BFS), and optimized Scanline algorithms to solve this safely and efficiently."

---

### Q2: Why does Recursive DFS crash, and why doesn't Iterative DFS/BFS crash?
**Answer:**  
"Every recursive function call pushes a heavy **stack frame** (local variables, return address) onto the **call stack**, which has a strict fixed limit (`sys.getrecursionlimit() = 1000` in Python).  
Iterative DFS and BFS replace the call stack with an explicit **`list` (stack)** or **`collections.deque` (queue)** allocated in **heap memory**, which can grow up to available RAM and never triggers `RecursionError`."

---

### Q3: Does iterative traversal eliminate memory usage completely?
**Answer:**  
"No! That is a common misconception. Iterative traversal eliminates **call-stack depth failure**, but it still needs **`O(K)` worst-case heap memory** proportional to the active frontier or visited region (for example, on a complex maze or fractal, or even on a uniform grid where our Iterative DFS pushed `179,701` tuples onto the stack for a `600x600` image)."

---

### Q4: Why did Iterative BFS (`deque`) beat Iterative DFS (`list` stack) on a `600x600` uniform grid?
**Answer:**  
"In our benchmarks on `600x600`, Iterative BFS took **`805.18 ms`** and **`2.87 MB`** peak memory, whereas Iterative DFS took **`1,177.52 ms`** and **`21.79 MB`**.  
Even though both are `O(K)` time, DFS dives deep along one branch while leaving unvisited side-neighbors piled up on the stack—reaching **`179,701` stacked items**! BFS expands in a smooth diagonal wavefront whose maximum frontier size is only **`600`** (`N`), resulting in far fewer heap allocations and much better memory usage."

---

### Q5: Why did you use `collections.deque` instead of a Python `list` for the BFS queue?
**Answer:**  
"In Python, `list.pop(0)` takes **`O(n)`** time because every remaining element has to shift one spot to the left. That would turn a `360,000`-cell flood fill into `O(K^2)` (~129 billion shifts)! `collections.deque.popleft()` is implemented as a doubly linked list of blocks and runs in **`O(1)`** time."

---

### Q6: How does Scanline Flood Fill work, and why was it ~10x faster than BFS?
**Answer:**  
"Instead of pushing and popping every single pixel, Scanline pops one seed `(r, c)`, scans left and right to paint the **entire horizontal span** `[left..right]` on that row at once, and then scans the rows above and below (`r-1` and `r+1`) pushing **only 1 seed per continuous matching span**.  
On `600x600` uniform grid, pushes dropped from **`360,000` to `600`**, max frontier dropped to **`1`**, and runtime dropped from `805.18 ms` (BFS) to **`81.89 ms`**."

---

### Q7: Can you name an input where Scanline is NOT the fastest?
**Answer:**  
"Yes! Our **Diagonal Staircase** adversarial test (`200x200` and `400x400`). Because each row only has 1 or 2 target pixels, Scanline has no wide horizontal spans to skip, yet still pays extra loop overhead checking `r-1` and `r+1`. On `200x200` Diagonal Staircase, **Iterative BFS (`0.26 ms`) beat Scanline (`0.31 ms`)**."

---

### Q8: What happens if `target_color == new_color`?
**Answer:**  
"If we didn't handle it early, DFS/BFS/Scanline would loop infinitely because painted cells would still equal `target_color`! So we check `if target_color == new_color: return result, stats` at the very start."

---

### Q9: Why do Iterative DFS and BFS paint a neighbor *before* pushing/enqueueing it?
**Answer:**  
"To prevent **duplicate entries** in the stack/queue! If cell `A` and cell `B` both neighbor unpainted cell `C`, and we only painted upon *popping*, both `A` and `B` would push `C`. Painting `C` immediately upon discovery marks it as visited in-place without needing a separate `visited` set."

---

### Q10: How did you verify correctness independently?
**Answer:**  
"We wrote an **independent fixed-point verification oracle** (`tests/oracle.py`) that uses neither recursion, stacks, queues, nor scanlines—just simple iterative grid passes—and checked all 4 algorithms across 14 unit tests covering normal, 1x1 boundary, no-op, checkerboard, 4- vs 8-neighbor diagonal bridges, long snake paths, diagonal staircases, and invalid inputs (empty, ragged, out-of-bounds)."
