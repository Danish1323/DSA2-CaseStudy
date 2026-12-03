# Deliverable 5: 4-Slide Presentation
**Case Study No. 124 — Flood Fill Optimization for Large Images**

---

## Slide 1 — Problem, Motivation & Objectives

### Why Recursive Flood Fill Fails on Large Images
- **Problem:** Replace all `4`-connected (or `8`-connected) cells matching `target_color` starting at `(start_row, start_col)`.
- **Baseline Failure:** Textbook **Recursive DFS** uses the system call stack (`sys.getrecursionlimit() = 1000` in Python).
  - Crashes with **`RecursionError`** on a mere `50 x 50` uniform image (`2,500` cells) or a `50 x 50` winding corridor.
- **Approaches Built & Verified:**
  1. **Recursive DFS** (Baseline)
  2. **Iterative DFS** (Explicit `list` stack on heap)
  3. **Iterative BFS** (Explicit `collections.deque` queue on heap)
  4. **Scanline Flood Fill** (Optimized horizontal span traversal)
- **Deliverable Links:**
  - [Problem Statement](../DSA%202%20PS.png) | [Algorithm Design Doc](01_algorithm_design.md) | [Source Code](../src/flood_fill.py)

---

## Slide 2 — Data Structures, Complexity & Invariants

### How Choice of Data Structure Controls Memory & Speed
| Approach | Data Structure | Traversal Time | Worst-Case Frontier | `600x600` Max Frontier | Safe on Large Grids? |
|---|---|---:|---:|---:|:---:|
| **Recursive DFS** | Call Stack | `O(K)` | `O(K)` frames | Crashes (`50x50`) | No |
| **Iterative DFS** | `list` (LIFO Stack) | `O(K)` | `O(K)` tuples | `179,701` | Yes |
| **Iterative BFS** | `deque` (FIFO Queue) | `O(K)` | `O(K)` tuples | `600` | Yes |
| **Scanline** | Span Scan + Stack | `O(K)` | `O(R + C)` typical | **`1`** | **Yes (Best)** |

- **Key Correctness Invariants:**
  1. Exact connected-component replacement (`target_color -> new_color`).
  2. Disconnected / non-target cells preserved untouched; input grid never mutated.
  3. Mark-before-push guarantees every cell enters the frontier at most once.
- **Verification:** `14/14` automated unit tests + independent fixed-point oracle ([`tests/test_flood_fill.py`](../tests/test_flood_fill.py), [`tests/oracle.py`](../tests/oracle.py)).

---

## Slide 3 — Benchmark Evidence & Trade-Offs

### Controlled Experiments (`5` repeats, Python `3.14.3`, `arm64`)

![Runtime Scaling on Uniform Regions](../benchmarks/charts/runtime_uniform.png)

- **Large Uniform (`600 x 600`, `360,000` cells):**
  - **Scanline:** **`81.89 ms`**, `600` pushes, `2,846 KB` peak (**9.8x faster** than BFS, **14.4x faster** than Iterative DFS).
  - **Iterative BFS:** `805.18 ms`, `360,000` pushes, `2,871 KB` peak.
  - **Iterative DFS:** `1,177.52 ms`, `360,000` pushes, **`21,792 KB`** peak (stack balloons to `179,701` items!).
- **Adversarial Input (`200 x 200` Diagonal Staircase):**
  - No horizontal runs -> **Iterative BFS (`0.26 ms`) beats Scanline (`0.31 ms`)**!
- **Links:** [Raw CSV](../benchmarks/results_raw.csv) | [Summary Table](../benchmarks/results_summary.md) | [Scenario Chart](../benchmarks/charts/runtime_by_scenario_200x200.png)

---

## Slide 4 — Conclusion, Limitation & Next Steps

### Engineering Recommendation
- **Use Scanline Flood Fill** as the default for large raster segmentation: eliminates `RecursionError`, slashes stack pushes from `O(N^2)` to `O(N)`, and achieves **~10x–14x speedup** on uniform regions.
- **Use Iterative BFS (`deque`)** when shortest-path expansion rings are needed or regions are ultra-thin 1-pixel diagonal/noisy paths.
- **Never use Recursive DFS** on unbounded image sizes.

### Limitation & Follow-Up Experiment
- **Limitation:** Input-preserving `copy_grid()` (`O(R * C)`) dominates runtime on tiny fills (`~0.30 ms` for a `5x5` shape in `600x600`) and uses nested Python lists instead of contiguous bytes.
- **Follow-Up:** Benchmark an in-place 1D `bytearray` / NumPy `uint8` Scanline vs. BFS on `2000 x 2000` real photographic masks with color tolerance.
- **Full Report & Study Materials:** [Analytical Report (5–7 pages)](02_analytical_report.md) | [Line-by-Line Code Guide](04_code_explained_line_by_line.md) | [Viva Q&A](05_project_viva_qa.md)
