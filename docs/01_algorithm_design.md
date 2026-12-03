# Deliverable 1: Algorithm Design Document
**Case Study No. 124 — Flood Fill Optimization for Large Images**

---

## 1. Problem Definition

A raster image is modeled as a 2D integer matrix (grid) `G` with `R` rows and `C` columns, where each cell `G[r][c]` stores a color/region label (an integer). Given a starting coordinate `(start_row, start_col)`, a replacement value `new_color`, and a neighbor connectivity rule (`4`-neighbor or `8`-neighbor), **Flood Fill** replaces `G[start_row][start_col]` and every cell connected to it via a path of cells sharing the original `target_color` with `new_color`.

The core engineering problem is that the standard textbook **recursive Depth-First Search (DFS)** solution stores one stack frame per recursive call on the **system call stack**. On large connected regions (even a `50 x 50` uniform image has `2,500` cells, exceeding Python's default `1,000`-frame call stack limit), recursive flood fill crashes with `RecursionError` (stack overflow).

---

## 2. Formal Specification: Inputs, Outputs, Constraints & Assumptions

### Input Format
- `grid`: 2D list of integers `list[list[int]]` with `R >= 1` rows and `C >= 1` columns.
- `start_row`: integer `0 <= start_row < R`.
- `start_col`: integer `0 <= start_col < C`.
- `new_color`: integer representing the replacement region label.
- `connectivity`: integer `4` (Up, Down, Left, Right) or `8` (4 cardinal + 4 diagonals). Defaults to `4`.

### Output Format
- `result_grid`: A new `R x C` 2D list with the connected target region replaced by `new_color`.
- `stats`: A dictionary of execution telemetry (`cells_painted`, `pushes_or_calls`, `neighbor_checks`, `max_frontier_size`).

### Constraints & Assumptions
1. **Rectangular Grid:** Every row in `grid` has the exact same number of columns `C`.
2. **Discrete Labels:** Cell equality is exact (`==`), suitable for segmented integer labels or quantized pixel values.
3. **Non-Destructive Execution:** Functions work on a copy of `grid` so callers and benchmark trials reuse input fixtures safely.
4. **Memory Model:** All iterative structures (Python `list` stack, `collections.deque` queue) reside in **heap memory**, which is bounded by available RAM rather than Python's fixed `sys.getrecursionlimit()` (`1,000` frames).

---

## 3. Correctness Invariants & Validation Rules

### Input Validation Rules (Preconditions)
1. **Non-empty rectangular shape:** `grid` must be non-empty, rows must be non-empty, and `len(grid[r]) == C` for all `0 <= r < R`.
2. **Valid coordinates:** `start_row` and `start_col` must be `int` within `[0, R - 1]` and `[0, C - 1]`.
3. **Valid connectivity:** `connectivity in {4, 8}`.

### Correctness Invariants (Must Hold for Every Algorithm)
1. **Invariant 1 — Exact Connected Component Coverage:** After execution, a cell `(r, c)` has changed from `target_color` to `new_color` **if and only if** there exists a valid `4`-connected (or `8`-connected) path from `(start_row, start_col)` to `(r, c)` consisting solely of cells that originally held `target_color`.
2. **Invariant 2 — Non-Target & Disconnected Preservation:** Any cell whose original value was not `target_color`, OR whose original value was `target_color` but is disconnected from `(start_row, start_col)`, retains its exact original value.
3. **Invariant 3 — Termination & Single-Paint Guarantee:** When `target_color != new_color`, every painted cell transitions `target_color -> new_color` **at most once**. Since the grid has finite size `R * C`, every traversal must terminate. When `target_color == new_color`, the algorithm exits immediately in `O(1)` work (after validation/copy).
4. **Invariant 4 — Input Immutability:** The caller's `grid` object is unchanged after execution.

---

## 4. Hand-Worked Small Example (5x5 Grid, 4-Neighbor)

Consider starting at `(0, 0)` with `new_color = 9` on:

```text
Row\Col |  0   1   2   3   4
--------+--------------------
   0    | [1]  1   1   2   2
   1    |  1   1   0   2   2
   2    |  1   0   0   2   3
   3    |  0   0   2   2   3
   4    |  0   2   2   3   3
```

Here `target_color = grid[0][0] = 1`.
- **Step 1 (Start):** Paint `(0, 0) -> 9`. Valid `4`-neighbors with value `1` are `(1, 0)` and `(0, 1)`.
- **Step 2 (BFS Wave 1):** Paint `(1, 0) -> 9` and `(0, 1) -> 9`.
- **Step 3 (BFS Wave 2):** From `(1, 0)`, discover `(2, 0)` and `(1, 1)`. From `(0, 1)`, discover `(0, 2)`. Paint them `9`.
- **Step 4:** Neighbors of `(0, 2)`, `(1, 1)`, `(2, 0)` are either `0`, `2`, out of bounds, or already `9`. Frontier becomes empty -> **Stop!**

**Total cells painted:** `6` cells: `(0,0), (0,1), (0,2), (1,0), (1,1), (2,0)`.  
Notice that `(0, 3)` is `2` (not `1`) and `(3, 0)` is `0` (not `1`), so the fill stops cleanly at the boundary.

**How Scanline Flood Fill handles this same 5x5 grid:**
1. Pop `(0, 0)`: scan left (`0`) and right (`2`) on Row 0 -> paints `(0,0), (0,1), (0,2)` in one horizontal pass! Inspects Row 1 columns `0..2`: finds span starting at `(1,0)` -> pushes `(1,0)` (just 1 seed!).
2. Pop `(1, 0)`: scan left (`0`) and right (`1`) on Row 1 -> paints `(1,0), (1,1)`. Inspects Row 0 (all `9`, no seeds) and Row 2 columns `0..1`: finds `(2,0)` -> pushes `(2,0)`.
3. Pop `(2, 0)`: scan left (`0`) and right (`0`) on Row 2 -> paints `(2,0)`. No matching neighbors in Row 1 or Row 3 -> **Done!**
Total seeds pushed: **3** (vs. 6 in Iterative BFS/DFS, and 25 function calls in Recursive DFS).

---

## 5. Algorithm Designs & Pseudocode

### Approach 1: Baseline — Recursive DFS Flood Fill
```text
FUNCTION RecursiveFloodFill(grid, r, c, new_color, connectivity):
    Validate(grid, r, c, connectivity)
    target <- grid[r][c]
    IF target == new_color: RETURN grid

    PROCEDURE DFS(row, col):
        IF row < 0 OR row >= R OR col < 0 OR col >= C: RETURN
        IF grid[row][col] != target: RETURN
        grid[row][col] <- new_color
        FOR (dr, dc) IN Directions(connectivity):
            DFS(row + dr, col + dc)

    DFS(r, c)
    RETURN grid
```

### Approach 2A: Primary Iterative — Explicit Stack DFS
```text
FUNCTION IterativeDFS(grid, start_r, start_c, new_color, connectivity):
    Validate(grid, start_r, start_c, connectivity)
    target <- grid[start_r][start_c]
    IF target == new_color: RETURN grid

    grid[start_r][start_c] <- new_color   // Mark BEFORE pushing to prevent duplicates
    stack <- [(start_r, start_c)]

    WHILE stack is not empty:
        (r, c) <- stack.POP()
        FOR (dr, dc) IN Directions(connectivity):
            nr <- r + dr
            nc <- c + dc
            IF 0 <= nr < R AND 0 <= nc < C AND grid[nr][nc] == target:
                grid[nr][nc] <- new_color
                stack.PUSH((nr, nc))
    RETURN grid
```

### Approach 2B: Primary Iterative — Explicit Queue BFS
```text
FUNCTION IterativeBFS(grid, start_r, start_c, new_color, connectivity):
    Validate(grid, start_r, start_c, connectivity)
    target <- grid[start_r][start_c]
    IF target == new_color: RETURN grid

    grid[start_r][start_c] <- new_color   // Mark BEFORE enqueueing
    queue <- Deque([(start_r, start_c)])

    WHILE queue is not empty:
        (r, c) <- queue.POP_LEFT()        // O(1) FIFO dequeue
        FOR (dr, dc) IN Directions(connectivity):
            nr <- r + dr
            nc <- c + dc
            IF 0 <= nr < R AND 0 <= nc < C AND grid[nr][nc] == target:
                grid[nr][nc] <- new_color
                queue.APPEND((nr, nc))
    RETURN grid
```

### Approach 3: Optimized Alternative — Scanline Flood Fill
```text
FUNCTION ScanlineFloodFill(grid, start_r, start_c, new_color, connectivity):
    Validate(grid, start_r, start_c, connectivity)
    target <- grid[start_r][start_c]
    IF target == new_color: RETURN grid

    stack <- [(start_r, start_c)]
    WHILE stack is not empty:
        (r, c) <- stack.POP()
        IF grid[r][c] != target: CONTINUE

        left <- c
        WHILE left > 0 AND grid[r][left - 1] == target:
            left <- left - 1

        right <- c
        WHILE right < C - 1 AND grid[r][right + 1] == target:
            right <- right + 1

        FOR col FROM left TO right:
            grid[r][col] <- new_color

        scan_start <- left  (or max(0, left - 1) if connectivity == 8)
        scan_end   <- right (or min(C - 1, right + 1) if connectivity == 8)

        FOR adj_r IN (r - 1, r + 1):
            IF 0 <= adj_r < R:
                in_span <- FALSE
                FOR col FROM scan_start TO scan_end:
                    IF grid[adj_r][col] == target:
                        IF NOT in_span:
                            stack.PUSH((adj_r, col))
                            in_span <- TRUE
                    ELSE:
                        in_span <- FALSE
    RETURN grid
```

---

## 6. Correctness Reasoning

1. **Why "Mark Before Push/Enqueue" Matters:** In Iterative DFS and BFS, if we painted a cell only when *popping* it instead of when *pushing* it, two different neighbors of an unpainted cell could both push that same cell onto the stack/queue! That wastes memory (`O(4 * K)` duplicates) and time. Painting `grid[nr][nc] = new_color` *before* `append`/`push` guarantees each reachable cell enters the frontier **exactly once**.
2. **Why Scanline Still Checks `if grid[r][c] != target: continue`:** In Scanline, two different rows or U-shaped obstacles can push two seeds on the same horizontal span before either seed is popped. When the first seed paints the entire horizontal span `[left..right]`, the second seed becomes `new_color`. Skipping already-painted seeds ensures no span is ever scanned twice.
3. **Why Scanline Expands `left - 1` to `right + 1` for 8-Neighbor:** A cell at `(r, left)` touches `(r - 1, left - 1)` diagonally. Expanding the adjacent-row scan window by 1 column on each side ensures diagonal bridges are never missed.

---

## 7. Time & Space Complexity Summary

Let `V = R * C` be total grid cells, and `K <= V` be the size of the connected component (number of painted cells). Note that `copy_grid(grid)` takes `O(V)` time and `O(V)` space for all methods to preserve input immutability. Excluding the output copy, the **traversal complexity** is:

| Approach | Traversal Time (Worst Case) | Auxiliary Frontier Space (Worst Case) | Typical Frontier on `N x N` Uniform Grid | Safe on Large Regions? |
|---|---|---|---|---|
| **Recursive DFS (Baseline)** | `O(K)` (`4K` or `8K` calls) | `O(K)` call-stack frames | `O(N^2)` depth -> **Crashes (`RecursionError`)** | **No** (crashes around `K > 990`) |
| **Iterative DFS (Stack)** | `O(K)` | `O(K)` heap stack (e.g., long snake/spiral) | Up to `O(N^2)` in worst spiral | **Yes** |
| **Iterative BFS (Queue)** | `O(K)` | `O(min(K, N))` on uniform, `O(K)` worst fractal | `~2N` perimeter wave | **Yes** |
| **Scanline (Optimized)** | `O(K)` (each cell scanned `<= 3` times) | `O(R + C)` typical, `O(K)` checkerboard/maze | `O(1)` to `O(N)` seeds | **Yes** (lowest frontier & pushes) |

> **Key Insight:** Iterative traversal removes the *call-stack depth crash*, NOT the *asymptotic memory need*: in the worst case (like a winding maze or space-filling curve), the explicit frontier can still grow proportionally to the frontier perimeter or visited region (`O(K)`).
