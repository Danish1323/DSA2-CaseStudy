"""
run_benchmarks.py — Reproducible controlled benchmark suite for Case Study No. 124.

Measures:
- Wall-clock runtime across 5 repeated trials per configuration (mean, median, min, max, stdev)
- Peak Python heap memory via tracemalloc (in KB)
- Exact operation counts (pushes/calls, neighbor checks, max frontier size, cells painted)
- Correctness status (including RecursionError detection for Recursive DFS)
- Hardware & software environment context

Outputs:
- benchmarks/results_raw.csv
- benchmarks/results_summary.md
- benchmarks/charts/*.png
"""

import csv
import os
import platform
import statistics
import sys
import tracemalloc
from datetime import datetime

# Allow running directly as `python3 benchmarks/run_benchmarks.py` from repo root
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

from benchmarks.chart_generator import draw_grouped_bar_chart, draw_line_chart
from src.flood_fill import (
    iterative_bfs_flood_fill,
    iterative_dfs_flood_fill,
    recursive_dfs_flood_fill,
    scanline_flood_fill,
)
from src.grid_utils import (
    make_diagonal_staircase_grid,
    make_small_shapes_grid,
    make_snake_grid,
    make_uniform_grid,
)

ALGORITHMS = [
    ("Recursive DFS (Baseline)", recursive_dfs_flood_fill),
    ("Iterative DFS (Stack)", iterative_dfs_flood_fill),
    ("Iterative BFS (Queue)", iterative_bfs_flood_fill),
    ("Scanline (Optimized)", scanline_flood_fill),
]

REPEATS = 5


def get_system_context():
    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "os": f"{platform.system()} {platform.release()} ({platform.machine()})",
        "processor": platform.processor() or platform.machine(),
        "cpu_cores": os.cpu_count(),
        "python_version": platform.python_version(),
        "recursion_limit": sys.getrecursionlimit(),
    }


def measure_single_run(algo_func, grid, start_row, start_col, new_color=9):
    """Runs one flood fill call while measuring time (ms) and peak heap memory (KB)."""
    tracemalloc.start()
    try:
        t0 = __import__("time").perf_counter()
        result_grid, stats = algo_func(grid, start_row, start_col, new_color, connectivity=4)
        elapsed_ms = (__import__("time").perf_counter() - t0) * 1000.0
        _, peak_bytes = tracemalloc.get_traced_memory()
        return {
            "status": "OK",
            "time_ms": elapsed_ms,
            "peak_kb": peak_bytes / 1024.0,
            "stats": stats,
            "result_grid": result_grid,
        }
    except RecursionError:
        _, peak_bytes = tracemalloc.get_traced_memory()
        return {
            "status": "RecursionError",
            "time_ms": None,
            "peak_kb": peak_bytes / 1024.0,
            "stats": None,
            "result_grid": None,
        }
    finally:
        tracemalloc.stop()


def benchmark_case(scenario_name, size_label, grid, start_row, start_col, raw_rows, summary_rows):
    """Runs all 4 algorithms REPEATS times on one test grid and verifies agreement."""
    reference_output = None

    for algo_name, algo_func in ALGORITHMS:
        times = []
        peaks = []
        last_stats = None
        status = "OK"

        for trial in range(1, REPEATS + 1):
            run = measure_single_run(algo_func, grid, start_row, start_col, new_color=9)
            status = run["status"]

            if status == "OK":
                times.append(run["time_ms"])
                peaks.append(run["peak_kb"])
                last_stats = run["stats"]

                if reference_output is None:
                    reference_output = run["result_grid"]
                else:
                    if run["result_grid"] != reference_output:
                        status = "MISMATCH"

                raw_rows.append({
                    "scenario": scenario_name,
                    "grid_size": size_label,
                    "cells_total": len(grid) * len(grid[0]),
                    "algorithm": algo_name,
                    "trial": trial,
                    "status": status,
                    "time_ms": f"{run['time_ms']:.4f}",
                    "peak_kb": f"{run['peak_kb']:.2f}",
                    "cells_painted": last_stats["cells_painted"],
                    "pushes_or_calls": last_stats["pushes_or_calls"],
                    "neighbor_checks": last_stats["neighbor_checks"],
                    "max_frontier_size": last_stats["max_frontier_size"],
                })
            else:
                raw_rows.append({
                    "scenario": scenario_name,
                    "grid_size": size_label,
                    "cells_total": len(grid) * len(grid[0]),
                    "algorithm": algo_name,
                    "trial": trial,
                    "status": status,
                    "time_ms": "",
                    "peak_kb": f"{run['peak_kb']:.2f}",
                    "cells_painted": "",
                    "pushes_or_calls": "",
                    "neighbor_checks": "",
                    "max_frontier_size": "",
                })
                # No need to repeat a RecursionError 5 times if deterministic, break after trial 1
                break

        if status == "OK" and times:
            summary_rows.append({
                "scenario": scenario_name,
                "grid_size": size_label,
                "cells_total": len(grid) * len(grid[0]),
                "algorithm": algo_name,
                "status": status,
                "mean_ms": statistics.mean(times),
                "median_ms": statistics.median(times),
                "min_ms": min(times),
                "max_ms": max(times),
                "stdev_ms": statistics.stdev(times) if len(times) > 1 else 0.0,
                "peak_kb": statistics.mean(peaks),
                "cells_painted": last_stats["cells_painted"],
                "pushes_or_calls": last_stats["pushes_or_calls"],
                "neighbor_checks": last_stats["neighbor_checks"],
                "max_frontier_size": last_stats["max_frontier_size"],
            })
        else:
            summary_rows.append({
                "scenario": scenario_name,
                "grid_size": size_label,
                "cells_total": len(grid) * len(grid[0]),
                "algorithm": algo_name,
                "status": status,
                "mean_ms": None,
                "median_ms": None,
                "min_ms": None,
                "max_ms": None,
                "stdev_ms": None,
                "peak_kb": statistics.mean(peaks) if peaks else None,
                "cells_painted": None,
                "pushes_or_calls": None,
                "neighbor_checks": None,
                "max_frontier_size": None,
            })


def main():
    ctx = get_system_context()
    print("Running benchmarks with context:", ctx)

    raw_rows = []
    summary_rows = []

    # 1. Large Uniform Region scaling
    uniform_sizes = [20, 50, 100, 200, 400, 600]
    for n in uniform_sizes:
        print(f"Benchmarking Uniform {n}x{n}...")
        grid = make_uniform_grid(n, n, 0)
        benchmark_case("Uniform Region", f"{n}x{n}", grid, 0, 0, raw_rows, summary_rows)

    # 2. Small Shape inside Large Grid (5x5 shape at center)
    for n in [100, 200, 400, 600]:
        print(f"Benchmarking Small Shape in {n}x{n}...")
        grid = make_small_shapes_grid(n, n)
        benchmark_case("Small Shape (5x5)", f"{n}x{n}", grid, n // 2, n // 2, raw_rows, summary_rows)

    # 3. Long Narrow Winding Path (Snake)
    for n in [20, 50, 100, 200]:
        print(f"Benchmarking Snake Path {n}x{n}...")
        grid = make_snake_grid(n, n)
        benchmark_case("Long Snake Path", f"{n}x{n}", grid, 0, 0, raw_rows, summary_rows)

    # 4. Adversarial Diagonal Staircase (Stresses Scanline)
    for n in [50, 100, 200, 400]:
        print(f"Benchmarking Diagonal Staircase {n}x{n}...")
        grid = make_diagonal_staircase_grid(n)
        benchmark_case("Diagonal Staircase", f"{n}x{n}", grid, 0, 0, raw_rows, summary_rows)

    # Save raw CSV
    bench_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(bench_dir, "results_raw.csv")
    fieldnames = [
        "scenario", "grid_size", "cells_total", "algorithm", "trial", "status",
        "time_ms", "peak_kb", "cells_painted", "pushes_or_calls",
        "neighbor_checks", "max_frontier_size",
    ]
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(raw_rows)
    print("Saved:", csv_path)

    # Save summary Markdown
    summary_path = os.path.join(bench_dir, "results_summary.md")
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write("# Benchmark Results Summary (Case Study No. 124)\n\n")
        f.write("## Hardware & Software Context\n\n")
        for k, v in ctx.items():
            f.write(f"- **{k}**: `{v}`\n")
        f.write(f"- **Repeats per configuration**: `{REPEATS}`\n\n")

        f.write("## Summary Table\n\n")
        f.write(
            "| Scenario | Grid Size | Algorithm | Status | Mean (ms) | Median (ms) | "
            "Stdev (ms) | Peak Mem (KB) | Cells Painted | Pushes/Calls | Max Frontier |\n"
        )
        f.write("|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|\n")
        for r in summary_rows:
            mean_s = f"{r['mean_ms']:.2f}" if r["mean_ms"] is not None else "—"
            med_s = f"{r['median_ms']:.2f}" if r["median_ms"] is not None else "—"
            std_s = f"{r['stdev_ms']:.2f}" if r["stdev_ms"] is not None else "—"
            pk_s = f"{r['peak_kb']:.1f}" if r["peak_kb"] is not None else "—"
            cp_s = f"{r['cells_painted']:,}" if r["cells_painted"] is not None else "—"
            pc_s = f"{r['pushes_or_calls']:,}" if r["pushes_or_calls"] is not None else "—"
            mf_s = f"{r['max_frontier_size']:,}" if r["max_frontier_size"] is not None else "—"
            f.write(
                f"| {r['scenario']} | {r['grid_size']} | {r['algorithm']} | {r['status']} | "
                f"{mean_s} | {med_s} | {std_s} | {pk_s} | {cp_s} | {pc_s} | {mf_s} |\n"
            )
    print("Saved:", summary_path)

    # Generate Charts
    charts_dir = os.path.join(bench_dir, "charts")
    os.makedirs(charts_dir, exist_ok=True)

    def lookup(scenario, size_lbl, algo_name, field):
        for r in summary_rows:
            if r["scenario"] == scenario and r["grid_size"] == size_lbl and r["algorithm"] == algo_name:
                return r[field]
        return None

    x_labels = [f"{n}x{n}" for n in uniform_sizes]
    algo_names = [a[0] for a in ALGORITHMS]

    runtime_series = {
        name: [lookup("Uniform Region", lbl, name, "mean_ms") for lbl in x_labels]
        for name in algo_names
    }
    draw_line_chart(
        os.path.join(charts_dir, "runtime_uniform.png"),
        "Runtime Scaling on Uniform Regions (Lower is Better)",
        x_labels,
        runtime_series,
        y_label="Mean Runtime (ms)",
    )

    frontier_series = {
        name: [lookup("Uniform Region", lbl, name, "max_frontier_size") for lbl in x_labels]
        for name in algo_names
    }
    draw_line_chart(
        os.path.join(charts_dir, "frontier_uniform.png"),
        "Max Frontier / Stack-Queue Size on Uniform Regions (Lower is Better)",
        x_labels,
        frontier_series,
        y_label="Max Frontier Entries",
    )

    # Scenario comparison at 200x200
    scenarios_200 = ["Uniform Region", "Small Shape (5x5)", "Long Snake Path", "Diagonal Staircase"]
    pushes_200 = {
        name: [lookup(sc, "200x200", name, "pushes_or_calls") for sc in scenarios_200]
        for name in algo_names
    }
    draw_grouped_bar_chart(
        os.path.join(charts_dir, "pushes_by_scenario_200x200.png"),
        "Stack/Queue Pushes by Scenario (200x200 Grid, Lower is Better)",
        ["Uniform", "Small 5x5", "Snake Path", "Diag Stair"],
        pushes_200,
        y_label="Total Pushes / Calls",
    )

    runtime_200 = {
        name: [lookup(sc, "200x200", name, "mean_ms") for sc in scenarios_200]
        for name in algo_names
    }
    draw_grouped_bar_chart(
        os.path.join(charts_dir, "runtime_by_scenario_200x200.png"),
        "Mean Runtime by Scenario (200x200 Grid, Lower is Better)",
        ["Uniform", "Small 5x5", "Snake Path", "Diag Stair"],
        runtime_200,
        y_label="Mean Runtime (ms)",
    )
    print("Generated 4 charts in:", charts_dir)


if __name__ == "__main__":
    main()
