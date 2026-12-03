# Deliverable 4: Analytical Report — Flood Fill Optimization for Large Images
**Case Study No. 124 | Data Structures and Algorithms II (DSA-2)**

---

## 1. Executive Summary

Flood fill is a fundamental raster-segmentation algorithm used in image editors ("paint bucket"), medical imaging, and geographical region labeling. While the textbook **Recursive Depth-First Search (DFS)** implementation is concise, it relies on the runtime call stack and fails catastrophically on large connected regions due to stack overflow (`RecursionError` in Python once path depth approaches `1,000`).

In this study, we implemented, independently verified, and benchmarked four flood fill variants under a unified `4`-neighbor and `8`-neighbor specification:
1. **Recursive DFS (Baseline)** — implicit call stack.
2. **Iterative DFS (Primary — Stack)** — explicit heap `list` stack.
3. **Iterative BFS (Primary — Queue)** — explicit heap `collections.deque` queue.
4. **Scanline Flood Fill (Optimized Alternative)** — horizontal span scanning with an explicit stack.

Across controlled experiments up to `600 x 600` (`360,000` cells), all three iterative algorithms eliminated `RecursionError` and matched our independent fixed-point oracle with 100% accuracy. On `600 x 600` uniform regions, **Scanline Flood Fill** achieved **`81.89 ms` mean runtime** (vs. `805.18 ms` for Iterative BFS and `1177.52 ms` for Iterative DFS — a **9.8x speedup over BFS** and **14.4x speedup over Iterative DFS**) while reducing stack pushes from `360,000` to `600` and peak frontier size to **`1`**. Conversely, on a narrow **Diagonal Staircase** (`200 x 200` and `400 x 400`), **Iterative BFS** slightly outperformed Scanline (`0.26 ms` vs `0.31 ms` at `200 x 200`), demonstrating that workload geometry dictates the optimal traversal strategy.

---

## 2. Experimental Methodology & Environment

### Hardware & Software Context
Recorded automatically by [`benchmarks/run_benchmarks.py`](../benchmarks/run_benchmarks.py) (see [`benchmarks/results_summary.md`](../benchmarks/results_summary.md)):
- **Operating System:** `Darwin 27.2.0 (arm64)` (macOS, Apple Silicon)
- **CPU Cores:** `10`
- **Python Version:** `3.14.3`
- **Python Call-Stack Limit:** `sys.getrecursionlimit() = 1000`
- **Trials per Configuration:** `5` repeated runs; timing via `time.perf_counter()`, heap peak memory via `tracemalloc`.
- **Correctness Oracle:** All outputs verified for exact equivalence across algorithms and validated on small/medium grids against an independent fixed-point reachability oracle ([`tests/oracle.py`](../tests/oracle.py)).

### Benchmark Scenarios
1. **Uniform Region (`20x20` to `600x600`):** Every cell matches `target_color`; tests large-scale scaling and worst-case connected component size (`K = N^2`).
2. **Small Shape (`5x5` inside `100x100` to `600x600`):** Only `25` cells match inside a large image; isolates preprocessing/copying overhead from traversal cost.
3. **Long Narrow Snake Path (`20x20` to `200x200`):** A 1-cell-wide serpentine corridor of `~N^2 / 2` cells; tests extreme path depth.
4. **Diagonal Staircase (`50x50` to `400x400`):** A 2-cell-wide staircase path along the main diagonal; adversarial input that removes Scanline's horizontal span advantage.

---

## 3. Quantitative Results & Visual Evidence

### 3.1 Large Uniform Region Scaling

| Grid Size | Algorithm | Status | Mean (ms) | Median (ms) | Stdev (ms) | Peak Mem (KB) | Pushes / Calls | Max Frontier |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `20x20` | Recursive DFS | OK | 1.79 | 1.44 | 0.82 | 25.5 | 1,601 | 401 |
| `20x20` | Iterative DFS | OK | 0.27 | 0.24 | 0.05 | 6.7 | 400 | 191 |
| `20x20` | Iterative BFS | OK | 0.22 | 0.22 | 0.00 | 4.6 | 400 | 20 |
| `20x20` | Scanline | OK | 0.11 | 0.10 | 0.00 | 3.4 | 20 | 1 |
| `50x50` | Recursive DFS | `RecursionError` | — | — | — | — | — | — |
| `50x50` | Iterative DFS | OK | 1.45 | 1.28 | 0.39 | 43.4 | 2,500 | 1,226 |
| `50x50` | Iterative BFS | OK | 1.21 | 1.20 | 0.02 | 21.2 | 2,500 | 50 |
| `50x50` | Scanline | OK | 0.54 | 0.50 | 0.06 | 20.0 | 50 | 1 |
| `200x200` | Iterative DFS | OK | 34.30 | 34.36 | 0.48 | 1,611.1 | 40,000 | 19,901 |
| `200x200` | Iterative BFS | OK | 19.61 | 19.57 | 0.41 | 323.6 | 40,000 | 200 |
| `200x200` | Scanline | OK | 7.67 | 7.63 | 0.31 | 320.8 | 200 | 1 |
| `600x600` | Iterative DFS | OK | 1,177.52 | 1,176.32 | 7.02 | 21,791.9 | 360,000 | 179,701 |
| `600x600` | Iterative BFS | OK | 805.18 | 804.50 | 3.92 | 2,870.9 | 360,000 | 600 |
| `600x600` | Scanline | OK | 81.89 | 82.41 | 1.34 | 2,846.3 | 600 | 1 |

![Runtime Scaling on Uniform Regions](../benchmarks/charts/runtime_uniform.png)

![Max Frontier Size on Uniform Regions](../benchmarks/charts/frontier_uniform.png)

**Trend Interpretation:**
1. **Baseline Failure:** Recursive DFS already fails at `50 x 50` (`2,500` cells) because a single DFS chain exceeds Python's `1,000`-frame call stack limit.
2. **Unexpected Divergence Between Iterative DFS and Iterative BFS:** Both are theoretically `O(K)` time, yet at `600 x 600`, Iterative DFS is **46% slower** (`1,177.5 ms` vs `805.2 ms`) and uses **7.6x more peak heap memory** (`21,792 KB` vs `2,871 KB`). Why? Look at `Max Frontier`: Iterative DFS stores **`179,701` tuples** on its stack simultaneously (~half the image!), whereas Iterative BFS stores at most **`600` tuples** (one diagonal wavefront). Allocating and resizing a 180k-element list of `(r, c)` tuples creates heavy GC/heap pressure and poor cache locality.
3. **Scanline Dominance on Uniform Regions:** Scanline reduces pushes from `360,000` to `600` (`N`) and keeps `Max Frontier = 1`, completing `600 x 600` in `81.89 ms`.

---

### 3.2 Scenario-Specific Analysis: Small Shapes vs. Large Uniform Regions & Adversarial Cases

![Mean Runtime by Scenario (200x200)](../benchmarks/charts/runtime_by_scenario_200x200.png)

![Pushes by Scenario (200x200)](../benchmarks/charts/pushes_by_scenario_200x200.png)

1. **Small Shapes (`5x5` inside `600x600`):**
   - Painted cells = `25` regardless of outer grid size.
   - Mean runtime at `600x600`: Recursive DFS `0.65 ms`, Iterative DFS `0.40 ms`, Iterative BFS `0.31 ms`, Scanline `0.30 ms`.
   - Peak memory is `~2,846–2,850 KB` for all four, because `copy_grid(grid)` (`O(R * C)`) dominates both time and memory when `K << R * C`. Even Recursive DFS succeeds safely here because recursion depth (`21`) is tiny.
2. **Long Narrow Snake Path (`200x200`, `20,100` cells):**
   - Recursive DFS crashes at `50x50` with `RecursionError`.
   - Iterative DFS (`16.12 ms`), Iterative BFS (`10.25 ms`), and Scanline (`3.95 ms`) all maintain `Max Frontier = 1` because a 1-cell corridor has zero branching! Scanline still wins because every horizontal even row (`200` cells wide) is painted in a single span without pushing individual pixels.
3. **Diagonal Staircase (`200x200` & `400x400`) — Adversarial Stress Test:**
   - On `200x200` (`399` cells): **Iterative BFS (`0.26 ms`) beats Scanline (`0.31 ms`)**; at `400x400` (`799` cells): **Iterative BFS (`0.67 ms`) beats Scanline (`0.71 ms`)**.
   - **Why?** Each row has at most `2` target cells. Scanline cannot amortize push/pop cost over wide spans, yet still pays extra loop overhead scanning `r - 1` and `r + 1` with `in_span` state tracking. Meanwhile, Recursive DFS (`17.10 ms` at `400x400`) survives because `800 < 1000`, though `25x` slower than BFS due to Python function-call frame overhead.

---

## 4. Deep-Dive Discussion (Case Questions & Further Investigation)

### 4.1 What Operation Dominates the Workload?
- In **pixel-by-pixel traversal** (Recursive DFS, Iterative DFS, Iterative BFS), the workload is dominated by **per-pixel frontier pushes/pops and 4-way/8-way neighbor coordinate checks** (`4 * K` checks plus `K` tuple allocations).
- In **Scanline**, pixel-level stack pushes drop from `O(K)` to `O(number of horizontal runs)`. When average horizontal run width `W` is large (`W = N` in uniform regions), frontier operations shrink by a factor of `W`, leaving **tight inner loop array indexing** (`row_data[col_idx] == target_color`) as the dominant cost. When `W` approaches `1–2` (checkerboard, thin diagonal, noisy textures), Scanline's per-row overhead matches or slightly exceeds `deque`-based BFS.

### 4.2 Why Iterative Traversal Avoids Stack Overflow but Still Uses `O(K)` Worst-Case Memory
Switching from recursion to an explicit stack/queue moves storage from the **fixed-size call stack** (which holds heavy C/Python stack frames and is capped at `1,000` frames in Python) to **dynamic heap memory**, eliminating `RecursionError`. However, heap memory is still bounded by the **maximum active frontier**:
- On a uniform `N x N` grid, BFS keeps `O(N)` frontier memory, whereas DFS can accumulate `O(N^2)` unpopped side-neighbors (`179,701` at `N = 600`).
- On an adversarial space-filling fractal / comb-shaped maze, even BFS or Scanline can require `O(K)` frontier entries.

### 4.3 Theoretical Complexity vs. Observed Performance
All three iterative algorithms share **`O(K)` traversal time** and **`O(R * C)` copying/output overhead**, yet their measured runtimes at `600 x 600` differ by **up to 14.4x** (`81.89 ms` vs `1177.52 ms`). Three non-asymptotic factors explain this gap:
1. **Preprocessing / Output Reconstruction (`copy_grid`):** Notice that on `Small Shape (5x5)` inside `600x600`, all algorithms spend `~0.30 ms` and `2.8 MB` merely duplicating the grid—completely hiding `O(K)` traversal cost.
2. **Data-Structure Maintenance:** Creating `360,000` `(r, c)` tuples and resizing a `180k`-element Python `list` (Iterative DFS) triggers far more heap allocations than a bounded `600`-element `deque` (BFS) or a `1`-element Scanline stack.
3. **Constant-Factor Loop Overhead:** Python's `for dr, dc in directions` executes tuple unpacking and 2D bounds checks (`0 <= nr < rows and 0 <= nc < cols`) `4 * 360,000 = 1.44 million` times in DFS/BFS, whereas Scanline loops linearly across a single row reference `row_data = result[r]`.

### 4.4 Guarantees, Assumptions, and Non-Guarantees
- **Guaranteed:** Termination on finite grids; exact `4`- or `8`-connected component replacement; input immutability; validation errors on invalid/ragged/out-of-bounds inputs.
- **Assumed:** Rectangular 2D integer grid; exact equality (`==`) defines region membership; grid fits in RAM.
- **Not Guaranteed:** Fuzzy/tolerance-based color matching (e.g., JPEG artifacts where `abs(a - b) <= tol`); sub-millisecond performance if `grid` copying is performed on huge multi-megapixel images when in-place mutation would suffice; immunity from memory exhaustion if `R * C` exceeds physical RAM.

### 4.5 Debugging Discrepancies Between Two Methods
If two flood fill implementations disagree on an output:
1. Shrink the failing grid to the smallest reproducible case (e.g., `3x3` or `4x4`).
2. Compare against the independent fixed-point oracle ([`tests/oracle.py`](../tests/oracle.py)).
3. Classify the root cause:
   - **Bug:** e.g., forgetting `left - 1` / `right + 1` expansion in 8-neighbor Scanline, or marking after pop instead of before push causing redundant work.
   - **Unclear specification:** e.g., one implementation assumed `4`-neighbor and the other `8`-neighbor connectivity.
   - **Tie-breaking difference:** DFS vs BFS visit cells in different *orders*, which is **not** a bug for final color output, though it does change intermediate snapshots or frontier counts.

---

## 5. Recommendation, Limitation & Follow-Up Experiment

- **Recommendation:** For large raster image segmentation in Python, use **Scanline Flood Fill** as the default production algorithm for general/large regions (nearly **10x faster** than BFS and **14x faster** than Iterative DFS on `600x600` uniform regions, with `O(1)`–`O(N)` stack usage). Fall back to **Iterative BFS (`collections.deque`)** only when inputs are known to be thin, noisy, 1-pixel diagonal structures or when shortest-path distance rings from the seed are required. **Never** use Recursive DFS on unbounded user images.
- **Key Limitation:** Our implementation copies the entire `R x C` Python nested list (`copy_grid`) before filling so inputs remain immutable, adding `~2.85 MB` of overhead at `600x600` even for a 25-pixel fill. Moreover, Python `list[list[int]]` stores boxed `int` pointers rather than contiguous C bytes.
- **Follow-Up Experiment:** Benchmark an **in-place, contiguous 1D `bytearray` or NumPy `uint8` buffer** implementation of Scanline vs. Iterative BFS on `2000 x 2000` (`4 MP`) real-world photographic masks with tolerance-based matching (`|pixel - target| <= threshold`) to quantify how contiguous memory layout and cache prefetching shift the crossover point.
