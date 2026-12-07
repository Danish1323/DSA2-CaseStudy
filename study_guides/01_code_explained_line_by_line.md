# Complete Line-by-Line Code & Concept Guide (Zero to Pro)

> **Who is this guide for?** Someone with **zero prior knowledge** of DSA or Python who wants to understand **every single concept and every single line** in our simplified single-file project [`src/flood_fill.py`](../src/flood_fill.py) (plus the test and benchmark files) and explain it confidently in a viva.

---

## Table of Contents
1. [Part 0 — Computer Science & Python From Absolute Zero](#part-0--computer-science--python-from-absolute-zero)
2. [Part 1 — Line-by-Line Walkthrough of `src/flood_fill.py` (Lines 1–276)](#part-1--line-by-line-walkthrough-of-srcflood_fillpy)
3. [Part 2 — Step-by-Step Hand Trace on a 5×5 Grid](#part-2--step-by-step-hand-trace-on-a-55-grid)
4. [Part 3 — Walkthrough of Tests (`tests/`) and Benchmarks (`benchmarks/`)](#part-3--walkthrough-of-tests-and-benchmarks)

---

## Part 0 — Computer Science & Python From Absolute Zero

Before reading Line 1 of `src/flood_fill.py`, understand these **7 simple building blocks**:

### 1. Variables, Lists, Tuples, and `deque`
- **Variable (`rows = 5`):** A named sticky note pointing to a value in memory.
- **List (`stack = [(0, 0)]`):** An ordered, changeable row of items numbered starting at `0`.
  - `stack.append(x)` puts `x` at the **end** (`O(1)` instant).
  - `stack.pop()` removes & returns from the **end** (`O(1)` instant).
  - `stack.pop(0)` removes from the **front**, forcing EVERY remaining item to shift left (`O(n)` slow!).
  - **Watch out for negative indices:** In Python, `grid[-1]` does NOT crash—it silently grabs the *last* row! That's why we explicitly check `if start_row < 0:`!
- **Tuple (`(r, c)`):** Like a list, but locked (cannot be edited). Perfect for `(row, col)` coordinates and lighter in RAM.
- **`collections.deque` (Double-Ended Queue):** Built specifically for fast Queues! Both `queue.append(x)` (back) and `queue.popleft()` (front) take **`O(1)`** instant time.

### 2. How a 2D Image Works in Python
```python
grid = [
    [1, 1, 0],  # Row 0 (top)
    [1, 2, 0],  # Row 1 (bottom)
]
```
- `grid[r][c]` gets the cell at **row `r`**, **column `c`**.
- `len(grid)` = number of rows. `len(grid[0])` = number of columns.
- **Up:** `(r - 1, c)` | **Down:** `(r + 1, c)` | **Left:** `(r, c - 1)` | **Right:** `(r, c + 1)`.

### 3. Why `b = grid` and `b = grid[:]` Are Bugs for 2D Grids!
- `b = grid` makes NO copy at all—editing `b` destroys `grid`.
- `b = grid[:]` copies only the *outer* list; the inner row lists are still shared!
- Our `copy_grid(grid)` loops `for row in grid: new_grid.append(row[:])` to copy **every inner row separately**, making `new_grid` 100% independent.

### 4. Call Stack vs. Heap Memory (Why Recursion Crashes)
- **Call Stack:** Every time a recursive function calls itself, Python puts a bookmark frame on the Call Stack. Python only allows **`1,000`** bookmarks (`sys.getrecursionlimit()`). On a `50 x 50` uniform grid (`2,500` cells), Recursive DFS blows past `1,000` and crashes with **`RecursionError`**.
- **Heap Memory:** Variables like `stack = []` or `queue = deque()` live in your computer's main RAM (gigabytes!), while your `while` loop only uses **1** Call Stack frame total—so iterative methods **never** crash with `RecursionError`!

### 5. Stack (LIFO) vs. Queue (FIFO)
- **Stack (LIFO = Last-In, First-Out):** `append()` + `pop()`. Always explores the *newest* neighbor first (**Iterative DFS**).
- **Queue (FIFO = First-In, First-Out):** `append()` + `popleft()`. Always explores the *oldest* neighbor first (**Iterative BFS**, expanding in smooth rings).

### 6. Clean Separation of Algorithm Logic and I/O
Notice [`src/flood_fill.py`](../src/flood_fill.py) is organized into 3 clean sections in ONE file:
- **Section 1:** Input validation & grid helpers (`validate_inputs`, `copy_grid`, `get_neighbors`).
- **Section 2:** The 4 Flood Fill algorithms—pure logic! They take a `grid` and return a new `grid` with **zero `print()`, `input()`, or `open()` inside**.
- **Section 3:** Printing, file reading/writing, and `main()` demo at the bottom.

### 7. `if __name__ == "__main__":`
Runs `main()` ONLY when you run `python -m src.flood_fill` directly—NOT when tests or benchmarks import functions from `src.flood_fill`.

---

## Part 1 — Line-by-Line Walkthrough of `src/flood_fill.py`

Open [`src/flood_fill.py`](../src/flood_fill.py) (`276` lines total) alongside this guide!

### Header & Import (Lines 1–15)
- **Lines 1–13:** Module docstring summarizing the 4 algorithms and the separation between pure algorithm logic and I/O.
- **Line 15:** `from collections import deque` — imports Python's fast `O(1)` queue for BFS.

---

### Section 1: Validation, Copying & Neighbors (Lines 22–65)

#### `validate_inputs(grid, start_row, start_col, connectivity)` (Lines 22–44)
- **Lines 24–25:** Checks `grid` is actually a `list` and is not empty (`[]`). If not, `raise ValueError(...)` stops immediately with a clear message.
- **Lines 27–28:** Checks `grid[0]` (the first row) is a non-empty `list` (catches `[[]]` or 1D `[1, 2, 3]`).
- **Lines 30–31:** Stores `num_rows = len(grid)` and `num_cols = len(grid[0])`.
- **Lines 33–35:** Loops over every `row` in `grid`. Ensures every row is a `list` and has the exact same length `num_cols` (catches uneven/ragged matrices like `[[1, 1], [1]]`).
- **Lines 37–38:** Ensures `start_row` and `start_col` are integers (`int`), raising `TypeError` if someone passes strings or decimals.
- **Lines 40–41:** Bounds check: blocks negative coordinates (`< 0`) and coordinates past the bottom/right edges (`>= num_rows` or `>= num_cols`).
- **Lines 43–44:** Ensures `connectivity` is strictly `4` or `8`.

#### `copy_grid(grid)` (Lines 47–52)
- **Line 49:** Starts with an empty list `new_grid = []`.
- **Lines 50–51:** Loops through each `row` in `grid`, slices a copy `row[:]`, and appends it to `new_grid`.
- **Line 52:** Returns the independent 2D copy.

#### `get_neighbors(r, c, connectivity)` (Lines 55–65)
- **Line 58:** Creates a list of the 4 cardinal neighbors around `(r, c)`: Up `(r - 1, c)`, Down `(r + 1, c)`, Left `(r, c - 1)`, Right `(r, c + 1)`.
- **Lines 59–64:** If `connectivity == 8`, appends the 4 diagonal neighbors `(r - 1, c - 1)`, `(r - 1, c + 1)`, `(r + 1, c - 1)`, `(r + 1, c + 1)`.
- **Line 65:** Returns the neighbor coordinate list.

---

### Section 2: The 4 Flood Fill Algorithms (Lines 72–206)

#### Algorithm 1: `recursive_dfs_flood_fill` (Lines 72–97)
- **Lines 74–76:** Validates inputs, makes safe `result = copy_grid(grid)`, and records `target_color = result[start_row][start_col]`.
- **Lines 78–79 (`target_color == new_color` Guard):** CRITICAL! If the clicked cell is already `new_color`, return `result` immediately! Without this check, changing `1` to `1` would keep finding `1` forever and crash!
- **Lines 81–82:** Stores grid dimensions `rows` and `cols`.
- **Lines 84–94 (`def dfs(r, c):`):** Inner recursive function:
  - **Lines 86–87 (Base Case 1):** If `(r, c)` stepped outside the grid, `return` (stop).
  - **Lines 88–89 (Base Case 2):** If `result[r][c]` is NOT `target_color` (either a different color OR already painted `new_color`!), `return`.
  - **Line 92:** Paints the cell `result[r][c] = new_color`.
  - **Lines 93–94:** Loops over every neighbor `(nr, nc)` and recursively calls `dfs(nr, nc)`.
- **Line 96:** Starts recursion at `(start_row, start_col)`.
- **Line 97:** Returns `result`.

#### Algorithm 2: `iterative_dfs_flood_fill` (Lines 100–123)
- **Lines 102–110:** Exact same validation, copy, `target_color == new_color` check, and `rows, cols`.
- **Lines 113–114 ("Paint Before Push" Rule):**
  - Paints `(start_row, start_col)` **first**, then puts `(start_row, start_col)` onto `stack = [(start_row, start_col)]`.
  - **Why paint BEFORE pushing?** If two cells `A` and `B` both neighbor unpainted cell `C`, painting `C` the instant we discover it guarantees `B` won't think `C` is still unpainted and push a duplicate copy of `C`!
- **Lines 116–121 (`while stack:`):**
  - **Line 117:** `r, c = stack.pop()` grabs the **most recently added** cell from the end of `stack` (LIFO).
  - **Line 118:** Loops through neighbors `(nr, nc)`.
  - **Line 119:** Checks `(nr, nc)` is inside bounds AND equals `target_color`.
  - **Lines 120–121:** Paints `result[nr][nc] = new_color` and pushes `(nr, nc)` onto `stack`.
- **Line 123:** Returns `result`.

#### Algorithm 3: `iterative_bfs_flood_fill` (Lines 126–149)
Compare Lines 126–149 with Lines 100–123—only **2 differences**:
- **Line 140:** `queue = deque([(start_row, start_col)])` instead of a Python `list`.
- **Line 143:** `r, c = queue.popleft()` pops from the **front** of the queue (`O(1)` FIFO) instead of the back!
- **Line 147:** `queue.append((nr, nc))` adds newly discovered cells to the **back** of the queue.

#### Algorithm 4: `scanline_flood_fill` (Lines 152–206)
- **Lines 154–163:** Same setup (`validate_inputs`, `copy_grid`, `target_color == new_color`, `rows`, `cols`), and initializes `stack = [(start_row, start_col)]`.
- **Line 165 (`while stack:`):** Loops while seed coordinates remain.
- **Line 166:** Pops seed `(r, c)`.
- **Lines 169–170:** `if result[r][c] != target_color: continue` — skips this seed if another horizontal line already painted it (e.g., when two paths meet around a U-shaped obstacle).
- **Lines 173–175 (Walk Left):** Starts `left = c`; while `left > 0` and cell to the left equals `target_color`, steps `left -= 1`.
- **Lines 177–179 (Walk Right):** Starts `right = c`; while `right < cols - 1` and cell to the right equals `target_color`, steps `right += 1`. Now `[left..right]` is the entire horizontal segment!
- **Lines 182–183 (Paint Whole Horizontal Segment):** Loops `col_idx` from `left` to `right` (`range(left, right + 1)`) and paints every cell on row `r` at once!
- **Lines 186–192 (4- vs 8-Neighbor Scan Window):**
  - If `connectivity == 4`, checks columns `left` through `right` on the rows above and below.
  - If `connectivity == 8`, expands by 1 column on each side (`max(0, left - 1)` to `min(cols - 1, right + 1)`) so diagonal touches are never missed!
- **Lines 195–204 (Scan Row Above `r - 1` & Row Below `r + 1`):**
  - **Line 195:** Loops `adj_r` over `(r - 1, r + 1)`.
  - **Line 196:** Checks `0 <= adj_r < rows` (stays inside the grid).
  - **Line 197:** `in_span = False` — boolean tracking whether we are currently inside a matching segment on `adj_r`.
  - **Lines 198–204:** Walks across `scan_start..scan_end`:
    - When hitting `target_color` with `in_span == False`, pushes `(adj_r, col_idx)` (**only 1 seed for the entire continuous run!**) and flips `in_span = True`.
    - When hitting any non-matching color, resets `in_span = False` so a later separate segment on the same row gets its own seed.
- **Line 206:** Returns `result`.

---

### Section 3: Input / Output & Demo Runner (Lines 213–276)
- **Lines 213–219 (`print_grid`):** Builds each row as a space-separated string and prints it cleanly.
- **Lines 222–233 (`load_grid_from_txt`):** Opens a `.txt` file with `with open(...)`, skips blank lines (`if stripped:`), converts each number with `int(token)`, and builds the 2D list.
- **Lines 236–243 (`save_grid_to_txt`):** Writes a 2D grid back out as space-separated rows in a `.txt` file.
- **Lines 246–272 (`main`):** Defines our `5 x 5` sample grid, runs all 4 functions on it, and prints every result.
- **Lines 275–276:** `if __name__ == "__main__": main()` runs the demo only when executed directly (`python -m src.flood_fill`).

---

## Part 2 — Step-by-Step Hand Trace on a 5×5 Grid

Sample grid starting at `(0, 0)` with `new_color = 9` (`target_color = 1`):
```text
1 1 1 2 2
1 1 0 2 2
1 0 0 2 3
0 0 2 2 3
0 2 2 3 3
```
- **Iterative DFS (`stack`):** Paints `(0,0)` -> pops `(0,0)`, pushes `(1,0),(0,1)` -> pops `(0,1)` (LIFO!), pushes `(1,1),(0,2)` -> pops `(0,2)` -> pops `(1,1)` -> pops `(1,0)`, pushes `(2,0)` -> pops `(2,0)`. Done (`6` cells painted, `6` pushes, max stack `3`).
- **Iterative BFS (`queue`):** Paints `(0,0)` -> `popleft()` `(0,0)`, appends `(1,0),(0,1)` -> `popleft()` `(1,0)` (FIFO!), appends `(2,0),(1,1)` -> `popleft()` `(0,1)`, appends `(0,2)` -> drains `(2,0), (1,1), (0,2)`. Done (`6` cells painted, `6` pushes, max queue `3`).
- **Scanline (`stack`):**
  1. Pop `(0,0)`: `left=0, right=2` -> paints Row 0 cols `0..2`. Checks Row 1 cols `0..2` -> finds `1` at `(1,0)` -> pushes `(1,0)` (`in_span` ignores `(1,1)`!).
  2. Pop `(1,0)`: `left=0, right=1` -> paints Row 1 cols `0..1`. Checks Row 0 (all `9`) and Row 2 cols `0..1` -> pushes `(2,0)`.
  3. Pop `(2,0)`: `left=0, right=0` -> paints `(2,0)`. Done (`6` cells painted, only **`3`** pushes, max stack **`1`**!).

---

## Part 3 — Walkthrough of Tests (`tests/`) and Benchmarks (`benchmarks/`)

1. **[`tests/grid_helpers.py`](../tests/grid_helpers.py):** Contains the test grid builders (`make_uniform_grid`, `make_small_shapes_grid`, `make_snake_grid`, `make_diagonal_staircase_grid`, `make_checkerboard_grid`) and `count_changed_cells`. Keeping these out of `src/` keeps `src/flood_fill.py` simple and focused!
2. **[`tests/oracle.py`](../tests/oracle.py):** Implements `independent_fixed_point_oracle`—repeatedly scans the grid marking neighbors of `reachable` cells until a pass changes nothing (no stacks, queues, scanlines, or recursion!). `verify_invariants` asserts every algorithm's output matches this oracle cell-for-cell.
3. **[`tests/test_flood_fill.py`](../tests/test_flood_fill.py):** Runs **14 `unittest` checks** covering normal 5×5, 1×1, no-op, checkerboard, uniform, 4- vs 8-neighbor diagonal bridges, 50×50 snake `RecursionError`, 30×30 diagonal staircase, 5×5 in 40×40, 150×150 uniform, and 4 invalid-input tests.
4. **[`benchmarks/run_benchmarks.py`](../benchmarks/run_benchmarks.py):** Runs each algorithm in `src/flood_fill.py` cleanly in two separate passes:
   - **Timing Pass (`measure_mem=False`):** 5 repeated trials via `time.perf_counter()` with `tracemalloc` **OFF** so profiler overhead never slows down runtimes!
   - **Memory Pass (`measure_mem=True`):** 1 pass with `tracemalloc` **ON** to measure peak Python heap memory in KB.
   - **Operation Count Pass (`count_operations`):** Counts exact pushes/calls, neighbor checks, and `max_frontier_size` cleanly outside `src/`.
   - Writes [`benchmarks/results_raw.csv`](../benchmarks/results_raw.csv) (plus a markdown summary if re-run) and generates 4 PNG charts via [`benchmarks/chart_generator.py`](../benchmarks/chart_generator.py), all packaged into [`deliverables/03_Benchmark_Package_Summary.pdf`](../deliverables/03_Benchmark_Package_Summary.pdf).
