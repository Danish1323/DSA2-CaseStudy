# Complete Line-by-Line Code & Concept Guide (Zero to Pro)

> **Who is this guide for?** Someone with **zero prior knowledge** of DSA or Python project structure who wants to understand **every single concept and every single line** in this repository and explain it like an expert in a viva.

---

## Part 0: Core Mental Models Before Reading a Single Line

### 1. What is a 2D Grid (Raster Image)?
In Python, an image/grid is a **list of lists** (`list[list[int]]`):
```python
grid = [
    [1, 1, 0],  # Row 0
    [1, 0, 0],  # Row 1
]
```
- `grid[r]` gives you the whole row `r`.
- `grid[r][c]` gives you the exact cell at **row `r`**, **column `c`**.
- `len(grid)` = number of rows (`R`).
- `len(grid[0])` = number of columns (`C`).
- **Golden Rule of 2D Coordinates:** Top-left is `(0, 0)`. Moving **Down** increases `r` (`+1`), **Up** decreases `r` (`-1`), **Right** increases `c` (`+1`), **Left** decreases `c` (`-1`).

### 2. Call Stack vs. Heap Memory (The Heart of Case Study No. 124)
When your program runs, Python uses two main areas of memory:
1. **Call Stack:** Stores currently active function calls. Every time a function calls *itself* (recursion), Python puts a new frame on top of the call stack. Python limits this stack to **1,000 frames** (`sys.getrecursionlimit()`). Exceeding it crashes with `RecursionError`.
2. **Heap Memory:** Stores data structures you create (`list`, `deque`, `dict`). It can grow as big as your computer's RAM (gigabytes!). Iterative algorithms store their pending work on the heap, so they **never** hit `RecursionError`.

### 3. Stack (LIFO) vs. Queue (FIFO)
- **Stack (Last-In, First-Out):** Like a stack of plates. `stack.append(x)` puts on top; `stack.pop()` removes from top. Explores one path deeply (**DFS**).
- **Queue (First-In, First-Out):** Like a ticket line. `queue.append(x)` joins the back; `queue.popleft()` leaves from the front. Explores outward in ripples/waves (**BFS**).
- **Pro Tip:** Never use `list.pop(0)` for a queue! Removing index `0` shifts every other item left (`O(N)` per pop). Always use `collections.deque` where `popleft()` is `O(1)`.

---

## Part 1: Line-by-Line Walkthrough of `src/grid_utils.py`

Let's inspect every function in [`src/grid_utils.py`](../src/grid_utils.py):

### `from collections import deque`
Imports Python's built-in fast double-ended queue (`deque`) for our component-counting helper.

### `validate_grid_and_start(grid, start_row, start_col, connectivity=4)`
Why validate first? **Defensive programming**: crash immediately with a clear message if bad input arrives rather than failing silently later.
1. `if not isinstance(grid, list) or len(grid) == 0:` — ensures `grid` is actually a Python `list` and not empty (`[]`).
2. `if not isinstance(grid[0], list) or len(grid[0]) == 0:` — ensures the first row is a non-empty list (`[[]]` is invalid).
3. `num_rows = len(grid)` and `num_cols = len(grid[0])` — captures expected dimensions.
4. `for r in range(num_rows):` checks every single row has length `num_cols`. If row 0 has 3 columns and row 1 has 2 columns (a "ragged" matrix), it raises `ValueError`.
5. `if not isinstance(start_row, int) or not isinstance(start_col, int):` — blocks floats/strings like `1.5` or `"0"`.
6. `if start_row < 0 or start_row >= num_rows ...` — blocks negative indices (in Python, `grid[-1]` silently grabs the *last* row instead of erroring—checking `< 0` prevents that classic bug!) and indices beyond `R-1` or `C-1`.
7. `if connectivity not in (4, 8):` — enforces only 4-neighbor or 8-neighbor modes.

### `copy_grid(grid)`
```python
return [row[:] for row in grid]
```
- **Beginner trap:** Writing `result = grid` only copies the *reference*—editing `result` would destroy the caller's original `grid`!
- Writing `grid[:]` (shallow copy) is ALSO a bug for 2D lists, because the inner row lists are still shared!
- `[row[:] for row in grid]` is a **list comprehension** that creates a brand-new slice copy of *every* inner row, making it completely independent.

### `format_grid(grid)`
Converts each row of integers into space-separated strings (`" ".join(str(cell) for cell in row)`) and joins rows with newlines `"\n"` for readable printing.

### Test Grid Generators
- `make_uniform_grid(rows, cols, fill_value=0)`: builds a `rows x cols` grid filled with `fill_value`.
- `make_small_shapes_grid(rows, cols)`: creates a `0`-filled grid with a small `5x5` square of `1`s at `(rows//2, cols//2)`. Used to test how algorithms behave when `K = 25` is tiny compared to `R * C`.
- `make_snake_grid(rows, cols)`: fills the grid with walls (`1`), then carves `0`s across every even row and leaves only 1 connector cell on odd rows (alternating right end and left end). This forces a single path of length `~rows * cols / 2`—ideal for triggering `RecursionError` on Recursive DFS!
- `make_diagonal_staircase_grid(size)`: places `0`s only at `(i, i)` and `(i, i+1)`. Every row has at most 2 cells of `0`—our **adversarial test** that strips Scanline of its horizontal-run advantage.
- `make_checkerboard_grid(rows, cols)`: sets `(r + c) % 2` so `0`s and `1`s alternate. Under 4-neighbor connectivity, every cell is an isolated 1-cell island.
- `count_connected_component_size(...)`: independent BFS using a `visited` `set()` to count cells in a component without modifying the grid.

---

## Part 2: Line-by-Line Walkthrough of `src/flood_fill.py`

Let's walk through every block of [`src/flood_fill.py`](../src/flood_fill.py).

### 1. `get_directions(connectivity)`
```python
if connectivity == 4:
    return [(-1, 0), (1, 0), (0, -1), (0, 1)]
return [
    (-1, 0), (1, 0), (0, -1), (0, 1),
    (-1, -1), (-1, 1), (1, -1), (1, 1),
]
```
- Each tuple `(dr, dc)` means **"delta row, delta column"** (how much to add to `(r, c)` to reach a neighbor):
  - `(-1, 0)` = Up, `(1, 0)` = Down, `(0, -1)` = Left, `(0, 1)` = Right.
  - Adding `(-1, -1), (-1, 1), (1, -1), (1, 1)` adds the 4 diagonal corners for `8`-neighbor connectivity.
- Putting directions in a list avoids repeating 4 or 8 separate `if` statements!

### 2. Shared Setup in All 4 Algorithms
Every algorithm starts identically:
1. `validate_grid_and_start(...)` — enforces all invariants before touching data.
2. `result = copy_grid(grid)` — makes a safe working copy.
3. `target_color = result[start_row][start_col]` — remembers the original color we want to replace.
4. `stats = { "cells_painted": 0, "pushes_or_calls": 0, "neighbor_checks": 0, "max_frontier_size": 0 }` — records exact operation counts so benchmarks measure real work fairly.
5. **Crucial Guard:**
   ```python
   if target_color == new_color:
       return result, stats
   ```
   **Why is this mandatory?** Suppose `target_color` is `1` and `new_color` is `1`. When we paint a cell `1`, it *still* equals `target_color` (`1`)! Without this guard, Recursive DFS, Iterative DFS, and Iterative BFS would visit neighbors infinitely (infinite recursion or infinite loop)!

### 3. `recursive_dfs_flood_fill` (Baseline)
Inside it, we define a nested helper `def dfs(r, c, depth):`:
- `stats["pushes_or_calls"] += 1` — counts every function call.
- `if depth > stats["max_frontier_size"]: stats["max_frontier_size"] = depth` — records deepest call-stack depth reached.
- **Base Case 1:** `if r < 0 or r >= rows or c < 0 or c >= cols: return` — stepped outside the grid, stop!
- **Base Case 2:** `if result[r][c] != target_color: return` — hit a wall, another color, or an *already painted* cell (`new_color`), stop!
- **Action:** `result[r][c] = new_color` and `stats["cells_painted"] += 1`.
- **Recursive Step:** Loop over `directions` and call `dfs(r + dr, c + dc, depth + 1)`.
- **Why does it crash on large grids?** Each nested call stays alive on Python's call stack until its children finish. At depth `1,000`, Python raises `RecursionError`.

### 4. `iterative_dfs_flood_fill` (Explicit Stack)
Let's trace the exact lines:
```python
result[start_row][start_col] = new_color
stats["cells_painted"] += 1

stack = [(start_row, start_col)]
stats["pushes_or_calls"] += 1
stats["max_frontier_size"] = 1
```
- **Key Pro Pattern ("Paint Before Push"):** We paint `(start_row, start_col)` *before* putting it onto `stack`. Why? Imagine cell `A` and cell `B` both sit next to unpainted cell `C`. If we only painted cells when *popping*, `A` would push `C`, and then `B` would ALSO push `C`! Painting immediately upon discovery guarantees each cell enters `stack` **at most once**.
- Inside `while stack:`:
  - Track peak `len(stack)`.
  - `r, c = stack.pop()` — takes the **most recently added** cell (LIFO).
  - For each `(dr, dc)` in `directions`:
    - `nr, nc = r + dr, c + dc`
    - `if 0 <= nr < rows and 0 <= nc < cols and result[nr][nc] == target_color:`
      - Paint `result[nr][nc] = new_color`, increment `cells_painted`, `stack.append((nr, nc))`, increment `pushes_or_calls`.

### 5. `iterative_bfs_flood_fill` (Explicit Queue)
Compare `iterative_bfs_flood_fill` with `iterative_dfs_flood_fill`:
- **Literally only TWO differences!**
  1. `queue = deque([(start_row, start_col)])` instead of `stack = [...]`.
  2. `r, c = queue.popleft()` instead of `stack.pop()`.
- **Why does changing `pop()` to `popleft()` change performance so dramatically?**
  - `pop()` (LIFO) dives deep into one branch while leaving unpopped neighbor branches sitting in memory (`179,701` items on `600x600`!).
  - `popleft()` (FIFO) processes all distance-`d` cells before any distance-`(d+1)` cells, keeping the frontier a thin diagonal ring (`600` items on `600x600`!).

### 6. `scanline_flood_fill` (Optimized Alternative)
Why push `360,000` individual pixels when a row has `600` matching pixels sitting side-by-side?
Let's trace every step inside `while stack:`:
1. `r, c = stack.pop()`
2. `if result[r][c] != target_color: continue`
   - Why can a popped seed already be painted? Because two separate paths (say, around a U-shaped obstacle) might have pushed two seeds that belong to the same horizontal line. When the first seed paints the whole line, the second seed is already `new_color`, so we skip it!
3. **Find Left Boundary:**
   ```python
   left = c
   while left > 0 and result[r][left - 1] == target_color:
       stats["neighbor_checks"] += 1
       left -= 1
   ```
   Walks left along row `r` until hitting column `0` or a non-target color.
4. **Find Right Boundary:**
   Walks right along row `r` until hitting `cols - 1` or a non-target color.
5. **Paint Entire Horizontal Span:**
   ```python
   row_data = result[r]
   for col_idx in range(left, right + 1):
       row_data[col_idx] = new_color
       stats["cells_painted"] += 1
   ```
   Saving `row_data = result[r]` avoids repeating the outer list lookup on every pixel.
6. **Set Adjacent-Row Scan Bounds:**
   - For `4`-neighbor: `scan_start = left`, `scan_end = right`.
   - For `8`-neighbor: `scan_start = max(0, left - 1)`, `scan_end = min(cols - 1, right + 1)` — expands by 1 column on each side so diagonal neighbors `(r ± 1, left - 1)` and `(r ± 1, right + 1)` are checked!
7. **The `in_span` State Machine (The Secret Sauce!):**
   ```python
   for adj_r in (r - 1, r + 1):
       if 0 <= adj_r < rows:
           adj_row_data = result[adj_r]
           in_span = False
           for col_idx in range(scan_start, scan_end + 1):
               stats["neighbor_checks"] += 1
               if adj_row_data[col_idx] == target_color:
                   if not in_span:
                       stack.append((adj_r, col_idx))
                       stats["pushes_or_calls"] += 1
                       in_span = True
               else:
                   in_span = False
   ```
   - Suppose row `r + 1` has `600` consecutive `0`s.
   - At `col_idx = 0`, `in_span` is `False` -> pushes `(r + 1, 0)` **once**, sets `in_span = True`.
   - For `col_idx = 1..599`, `in_span` is `True` -> pushes **nothing**!
   - If a wall of `1`s splits row `r + 1` into two separate runs of `0`s, hitting the `1` resets `in_span = False`, so the next `0`-run gets its own 1 seed!

---

## Part 3: Walkthrough of `src/io_handler.py`, `tests/oracle.py`, `tests/test_flood_fill.py`, and `benchmarks/run_benchmarks.py`

1. **[`src/io_handler.py`](../src/io_handler.py):**
   - `load_grid_from_txt`, `save_grid_to_txt`, `load_case_from_json`: cleanly isolate file reading/writing from algorithm code.
   - `if __name__ == "__main__": main()`: Python idiom that runs `main()` *only* when you execute the file directly, not when another file imports it.
2. **[`tests/oracle.py`](../tests/oracle.py):**
   - `independent_fixed_point_oracle`: deliberately avoids stacks, queues, recursion, and scanlines. It marks `(start_row, start_col)` `True` in a boolean grid `reachable`, then loops over the entire grid repeatedly spreading `True` to matching neighbors until a full pass makes zero changes. Slow (`O((R*C)^2)`), but crystal-clear and impossible to confuse with our fast algorithms!
   - `verify_invariants`: asserts exact shape and cell-for-cell equality with the oracle.
3. **[`tests/test_flood_fill.py`](../tests/test_flood_fill.py):**
   - Inherits from `unittest.TestCase`.
   - Uses `self.subTest(algo=...)` so if one algorithm fails, we see the exact algorithm name.
   - Uses `with self.assertRaises(RecursionError):` to *prove* Recursive DFS fails on `50x50` snake and `150x150` uniform grids while all 3 iterative methods pass!
4. **[`benchmarks/run_benchmarks.py`](../benchmarks/run_benchmarks.py):**
   - `tracemalloc.start()` / `tracemalloc.get_traced_memory()` / `tracemalloc.stop()`: Python's built-in heap memory profiler returning `(current_bytes, peak_bytes)`.
   - `time.perf_counter()`: highest-resolution wall-clock timer in Python for benchmarking.
   - `statistics.mean`, `median`, `stdev`: summarizes the 5 repeated trials per case, writing `results_raw.csv`, `results_summary.md`, and calling `chart_generator.py` to draw the 4 PNG charts.
