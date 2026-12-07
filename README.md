# Case Study No. 124 — Flood Fill Optimization for Large Images

> **Course:** Data Structures and Algorithms II (DSA-2), ITM Skills University  
> **Topic:** DFS/BFS, Iterative Traversal, Memory Analysis, and Scanline Optimization  
> **Language:** Python 3 (Single-file beginner source code + `uv` virtual environment)

---

## Project Structure (Clean Separation)

```text
DSA-2 Case Study/
├── README.md                          <- You are here! Build, run & submission index
├── DSA 2 PS.png                       <- Official Problem Statement
├── Syllabus/                          <- DSA-1 & DSA-2 official syllabus images
├── requirements.txt                   <- Python dependencies (pillow)
│
├── deliverables/                      <- JURY SUBMISSIONS ONLY (Polished PDFs)
│   ├── 01_Algorithm_Design_Document.pdf
│   ├── 02_Analytical_Report.pdf          (6 pages with embedded charts & tables)
│   ├── 03_Benchmark_Package_Summary.pdf  (6 pages with full benchmark evidence)
│   └── 04_Presentation_4_Slides.pdf      (4 landscape 16:9 presentation slides)
│
├── src/                               <- Single beginner-friendly Python source file
│   └── flood_fill.py                  <- All 4 algorithms + helpers + demo
│
├── tests/                             <- Automated tests + independent verification oracle
│   ├── grid_helpers.py                <- Test & benchmark grid generators
│   ├── oracle.py                      <- Independent fixed-point verification oracle
│   └── test_flood_fill.py             <- 14 unit tests (normal, boundary, adversarial, invalid)
│
├── data/                              <- Sample JSON test cases with expected outputs
│   ├── sample_5x5_normal.json
│   └── sample_diagonal_8conn.json
│
├── benchmarks/                        <- Controlled benchmark scripts, CSV & PNG charts
│   ├── run_benchmarks.py              <- Benchmark runner (timing, tracemalloc memory, ops)
│   ├── chart_generator.py             <- PNG chart renderer (Pillow)
│   ├── results_raw.csv                <- Raw trial-by-trial measurements
│   └── charts/                        <- High-resolution PNG charts
│
├── study_guides/                      <- YOUR PERSONAL PREP (Code & Viva Walkthroughs)
│   ├── 01_code_explained_line_by_line.md
│   └── 02_project_viva_qa.md
│
└── dsa_mastery/                       <- YOUR PERSONAL PREP (Complete DSA-1 & DSA-2 Syllabus)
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

## How to Run Everything (with `uv` & `.venv`)

A `uv` virtual environment (`.venv`) with `pillow` is already configured. Open your terminal inside `DSA-2 Case Study` and activate it:

```bash
source .venv/bin/activate
```
*(To recreate from scratch: `uv venv .venv && uv pip install -r requirements.txt`)*

### 1. Run the Quick 5×5 Demo
```bash
python -m src.flood_fill
```

### 2. Run All 14 Unit Tests (Including Independent Oracle Checks)
```bash
python -m unittest discover -s tests -v
```

### 3. Re-run Benchmarks & Regenerate CSV + PNG Charts
```bash
python benchmarks/run_benchmarks.py
```

---

## Personal Study & Viva Preparation Order
1. **Master the project code from zero:** [`study_guides/01_code_explained_line_by_line.md`](study_guides/01_code_explained_line_by_line.md)
2. **Prepare for case study viva cross-questions:** [`study_guides/02_project_viva_qa.md`](study_guides/02_project_viva_qa.md)
3. **Master the entire DSA-1 & DSA-2 syllabus:** [`dsa_mastery/00_roadmap_and_how_to_study.md`](dsa_mastery/00_roadmap_and_how_to_study.md) through `08`
