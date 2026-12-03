# Case Study No. 124 — Flood Fill Optimization for Large Images

> **Course:** Data Structures and Algorithms II (DSA-2), ITM Skills University  
> **Topic:** DFS/BFS, Iterative Traversal, Memory Analysis, and Scanline Optimization  
> **Language:** Python 3 (Standard Library + Pillow for chart images; zero complex syntax!)

---

## Project Structure

```text
DSA-2 Case Study/
├── README.md                          <- You are here! How to run everything
├── DSA 2 PS.png                       <- Official Problem Statement
├── Syllabus/                          <- DSA-1 & DSA-2 official syllabus images
│
├── src/                               <- Clean, beginner-friendly source code
│   ├── flood_fill.py                  <- All 4 flood fill algorithms (pure logic, no I/O)
│   ├── grid_utils.py                  <- Grid validators, copiers, and test grid generators
│   └── io_handler.py                  <- File reading/writing + demo runner
│
├── tests/                             <- Automated tests + independent verification oracle
│   ├── oracle.py                      <- Independent fixed-point verification oracle
│   └── test_flood_fill.py             <- 14 unit tests (normal, boundary, adversarial, invalid)
│
├── data/                              <- Sample JSON test cases with expected outputs
│   ├── sample_5x5_normal.json
│   └── sample_diagonal_8conn.json
│
├── benchmarks/                        <- Controlled experiments, raw data & charts
│   ├── run_benchmarks.py              <- Benchmark script (time, tracemalloc memory, op counts)
│   ├── chart_generator.py             <- Generates PNG charts using Pillow
│   ├── results_raw.csv                <- Raw trial-by-trial data
│   ├── results_summary.md             <- Summary tables with mean/median/stdev/memory
│   └── charts/                        <- PNG charts for report & slides
│
├── docs/                              <- All Case Study Deliverables + Code Walkthrough
│   ├── 01_algorithm_design.md         <- Deliverable 1: Design doc, pseudocode, invariants, Big-O
│   ├── 02_analytical_report.md        <- Deliverable 4: Full 5–7 page analytical report
│   ├── 03_presentation_4_slides.md    <- Deliverable 5: 4-slide presentation with deliverable links
│   ├── 04_code_explained_line_by_line.md <- Zero-to-pro walkthrough of EVERY line of project code
│   └── 05_project_viva_qa.md          <- Viva Q&A specifically for Case Study No. 124
│
└── dsa_mastery/                       <- Complete DSA-1 & DSA-2 Syllabus Mastery Guides (9 files)
    ├── 00_roadmap_and_how_to_study.md
    ├── 01_complexity_and_recursion_basics.md
    ├── 02_searching_sorting_and_file_org.md
    ├── 03_array_optimization_techniques.md
    ├── 04_linked_lists_complete.md
    ├── 05_stacks_and_queues.md
    ├── 06_trees_bst_avl_and_heaps.md
    ├── 07_hashing_and_graph_representations.md
    └── 08_graph_algorithms_bfs_dfs_sp_mst.md
```

---

## How to Run Everything (Step-by-Step with `uv` & `.venv`)

A `uv` virtual environment (`.venv`) with `pillow` (`requirements.txt`) is already set up in this project!

Open your Terminal in the `DSA-2 Case Study` folder and activate the virtual environment:

```bash
source .venv/bin/activate
```

*(If you ever need to recreate `.venv` from scratch, run `uv venv .venv && uv pip install -r requirements.txt`.)*

### 1. Run the Quick Demo (See all 4 algorithms on a 5x5 grid)
```bash
python -m src.io_handler
```
*(Or without activating: `.venv/bin/python -m src.io_handler` or `uv run python -m src.io_handler`)*

### 2. Run the Full Automated Test Suite (14 tests + Independent Oracle)
```bash
python -m unittest discover -s tests -v
```

### 3. Re-run All Benchmarks and Regenerate CSV + Charts
```bash
python benchmarks/run_benchmarks.py
```

---

## Quick Navigation for Your Exam & Viva

1. **Need to understand the project code from scratch?** Start with [`docs/04_code_explained_line_by_line.md`](docs/04_code_explained_line_by_line.md).
2. **Preparing your case study submission?** Review [`docs/01_algorithm_design.md`](docs/01_algorithm_design.md), [`docs/02_analytical_report.md`](docs/02_analytical_report.md), [`benchmarks/results_summary.md`](benchmarks/results_summary.md), and [`docs/03_presentation_4_slides.md`](docs/03_presentation_4_slides.md).
3. **Preparing for the viva on the case study?** Read [`docs/05_project_viva_qa.md`](docs/05_project_viva_qa.md).
4. **Preparing for the viva on the entire DSA-1 & DSA-2 syllabus?** Study [`dsa_mastery/00_roadmap_and_how_to_study.md`](dsa_mastery/00_roadmap_and_how_to_study.md) through `08`.
