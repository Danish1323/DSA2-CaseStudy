"""
run_benchmarks.py — Reproducible controlled benchmark suite for Case Study No. 124.

Times and profiles memory directly on the clean beginner functions in src/flood_fill.py,
then runs a separate instrumentation pass inside this benchmark file to count
exact pushes/calls, neighbor checks, and max frontier size.
"""

from collections import deque
import csv
import os
import platform
import statistics
import sys
import time
import tracemalloc
from datetime import datetime

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

from benchmarks.chart_generator import draw_grouped_bar_chart, draw_line_chart
from src.flood_fill import (
    copy_grid,
    get_neighbors,
    iterative_bfs_flood_fill,
    iterative_dfs_flood_fill,
    recursive_dfs_flood_fill,
    scanline_flood_fill,
)
from tests.grid_helpers import (
    count_changed_cells,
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


def count_operations(algo_name, grid, start_row, start_col, new_color=9, connectivity=4):
    """Separate operation counter mirroring src/flood_fill.py so src stays simple."""
    result = copy_grid(grid)
    target = result[start_row][start_col]
    rows, cols = len(result), len(result[0])
    pushes_or_calls = 0
    neighbor_checks = 0
    max_frontier = 0

    if target == new_color:
        return {"pushes_or_calls": 0, "neighbor_checks": 0, "max_frontier_size": 0}

    if algo_name == "Recursive DFS (Baseline)":
        def dfs(r, c, depth):
            nonlocal pushes_or_calls, neighbor_checks, max_frontier
            pushes_or_calls += 1
            if depth > max_frontier:
                max_frontier = depth
            if r < 0 or r >= rows or c < 0 or c >= cols or result[r][c] != target:
                return
            result[r][c] = new_color
            for nr, nc in get_neighbors(r, c, connectivity):
                neighbor_checks += 1
                dfs(nr, nc, depth + 1)
        dfs(start_row, start_col, 1)

    elif algo_name == "Iterative DFS (Stack)":
        result[start_row][start_col] = new_color
        stack = [(start_row, start_col)]
        pushes_or_calls = 1
        max_frontier = 1
        while stack:
            if len(stack) > max_frontier:
                max_frontier = len(stack)
            r, c = stack.pop()
            for nr, nc in get_neighbors(r, c, connectivity):
                neighbor_checks += 1
                if 0 <= nr < rows and 0 <= nc < cols and result[nr][nc] == target:
                    result[nr][nc] = new_color
                    stack.append((nr, nc))
                    pushes_or_calls += 1

    elif algo_name == "Iterative BFS (Queue)":
        result[start_row][start_col] = new_color
        queue = deque([(start_row, start_col)])
        pushes_or_calls = 1
        max_frontier = 1
        while queue:
            if len(queue) > max_frontier:
                max_frontier = len(queue)
            r, c = queue.popleft()
            for nr, nc in get_neighbors(r, c, connectivity):
                neighbor_checks += 1
                if 0 <= nr < rows and 0 <= nc < cols and result[nr][nc] == target:
                    result[nr][nc] = new_color
                    queue.append((nr, nc))
                    pushes_or_calls += 1

    elif algo_name == "Scanline (Optimized)":
        stack = [(start_row, start_col)]
        pushes_or_calls = 1
        max_frontier = 1
        while stack:
            if len(stack) > max_frontier:
                max_frontier = len(stack)
            r, c = stack.pop()
            if result[r][c] != target:
                continue
            left = c
            while left > 0 and result[r][left - 1] == target:
                neighbor_checks += 1
                left -= 1
            right = c
            while right < cols - 1 and result[r][right + 1] == target:
                neighbor_checks += 1
                right += 1
            for col_idx in range(left, right + 1):
                result[r][col_idx] = new_color
            scan_start = left if connectivity == 4 else max(0, left - 1)
            scan_end = right if connectivity == 4 else min(cols - 1, right + 1)
            for adj_r in (r - 1, r + 1):
                if 0 <= adj_r < rows:
                    in_span = False
                    for col_idx in range(scan_start, scan_end + 1):
                        neighbor_checks += 1
                        if result[adj_r][col_idx] == target:
                            if not in_span:
                                stack.append((adj_r, col_idx))
                                pushes_or_calls += 1
                                in_span = True
                        else:
                            in_span = False

    return {
        "pushes_or_calls": pushes_or_calls,
        "neighbor_checks": neighbor_checks,
        "max_frontier_size": max_frontier,
    }


def measure_single_run(algo_func, grid, start_row, start_col, new_color=9, measure_mem=False):
    """
    Runs one flood fill call.
    Separates pure wall-clock timing (measure_mem=False, zero profiler distortion)
    from tracemalloc heap memory profiling (measure_mem=True).
    """
    if measure_mem:
        tracemalloc.start()
    try:
        t0 = time.perf_counter()
        result_grid = algo_func(grid, start_row, start_col, new_color, connectivity=4)
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        peak_kb = (tracemalloc.get_traced_memory()[1] / 1024.0) if measure_mem else None
        return {
            "status": "OK",
            "time_ms": elapsed_ms,
            "peak_kb": peak_kb,
            "result_grid": result_grid,
        }
    except RecursionError:
        peak_kb = (tracemalloc.get_traced_memory()[1] / 1024.0) if measure_mem else None
        return {
            "status": "RecursionError",
            "time_ms": None,
            "peak_kb": peak_kb,
            "result_grid": None,
        }
    finally:
        if measure_mem:
            tracemalloc.stop()


def benchmark_case(scenario_name, size_label, grid, start_row, start_col, raw_rows, summary_rows):
    """Runs all 4 algorithms REPEATS times on one test grid and verifies agreement."""
    reference_output = None

    for algo_name, algo_func in ALGORITHMS:
        times = []
        status = "OK"
        cells_painted = None
        op_stats = None

        # Separate memory pass (tracemalloc ON) so timing trials have zero profiler overhead
        mem_run = measure_single_run(algo_func, grid, start_row, start_col, new_color=9, measure_mem=True)
        peak_kb = mem_run["peak_kb"]

        for trial in range(1, REPEATS + 1):
            run = measure_single_run(algo_func, grid, start_row, start_col, new_color=9, measure_mem=False)
            status = run["status"]

            if status == "OK":
                times.append(run["time_ms"])

                if reference_output is None:
                    reference_output = run["result_grid"]
                elif run["result_grid"] != reference_output:
                    status = "MISMATCH"

                if cells_painted is None:
                    cells_painted = count_changed_cells(grid, run["result_grid"])
                    op_stats = count_operations(algo_name, grid, start_row, start_col, new_color=9)

                raw_rows.append({
                    "scenario": scenario_name,
                    "grid_size": size_label,
                    "cells_total": len(grid) * len(grid[0]),
                    "algorithm": algo_name,
                    "trial": trial,
                    "status": status,
                    "time_ms": f"{run['time_ms']:.4f}",
                    "peak_kb": f"{peak_kb:.2f}" if peak_kb is not None else "",
                    "cells_painted": cells_painted,
                    "pushes_or_calls": op_stats["pushes_or_calls"],
                    "neighbor_checks": op_stats["neighbor_checks"],
                    "max_frontier_size": op_stats["max_frontier_size"],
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
                    "peak_kb": f"{peak_kb:.2f}" if peak_kb is not None else "",
                    "cells_painted": "",
                    "pushes_or_calls": "",
                    "neighbor_checks": "",
                    "max_frontier_size": "",
                })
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
                "peak_kb": peak_kb,
                "cells_painted": cells_painted,
                "pushes_or_calls": op_stats["pushes_or_calls"],
                "neighbor_checks": op_stats["neighbor_checks"],
                "max_frontier_size": op_stats["max_frontier_size"],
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
                "peak_kb": peak_kb,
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

    uniform_sizes = [20, 50, 100, 200, 400, 600]
    for n in uniform_sizes:
        print(f"Benchmarking Uniform {n}x{n}...")
        grid = make_uniform_grid(n, n, 0)
        benchmark_case("Uniform Region", f"{n}x{n}", grid, 0, 0, raw_rows, summary_rows)

    for n in [100, 200, 400, 600]:
        print(f"Benchmarking Small Shape in {n}x{n}...")
        grid = make_small_shapes_grid(n, n)
        benchmark_case("Small Shape (5x5)", f"{n}x{n}", grid, n // 2, n // 2, raw_rows, summary_rows)

    for n in [20, 50, 100, 200]:
        print(f"Benchmarking Snake Path {n}x{n}...")
        grid = make_snake_grid(n, n)
        benchmark_case("Long Snake Path", f"{n}x{n}", grid, 0, 0, raw_rows, summary_rows)

    for n in [50, 100, 200, 400]:
        print(f"Benchmarking Diagonal Staircase {n}x{n}...")
        grid = make_diagonal_staircase_grid(n)
        benchmark_case("Diagonal Staircase", f"{n}x{n}", grid, 0, 0, raw_rows, summary_rows)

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

    charts_dir = os.path.join(bench_dir, "charts")
    os.makedirs(charts_dir, exist_ok=True)

    def lookup(scenario, size_lbl, algo_name, field):
        for r in summary_rows:
            if r["scenario"] == scenario and r["grid_size"] == size_lbl and r["algorithm"] == algo_name:
                return r[field]
        return None

    x_labels = [f"{n}x{n}" for n in uniform_sizes]
    algo_names = [a[0] for a in ALGORITHMS]

    draw_line_chart(
        os.path.join(charts_dir, "runtime_uniform.png"),
        "Runtime Scaling on Uniform Regions (Lower is Better)",
        x_labels,
        {name: [lookup("Uniform Region", lbl, name, "mean_ms") for lbl in x_labels] for name in algo_names},
        y_label="Mean Runtime (ms)",
    )

    draw_line_chart(
        os.path.join(charts_dir, "frontier_uniform.png"),
        "Max Frontier / Stack-Queue Size on Uniform Regions (Lower is Better)",
        x_labels,
        {name: [lookup("Uniform Region", lbl, name, "max_frontier_size") for lbl in x_labels] for name in algo_names},
        y_label="Max Frontier Entries",
    )

    scenarios_200 = ["Uniform Region", "Small Shape (5x5)", "Long Snake Path", "Diagonal Staircase"]
    draw_grouped_bar_chart(
        os.path.join(charts_dir, "pushes_by_scenario_200x200.png"),
        "Stack/Queue Pushes by Scenario (200x200 Grid, Lower is Better)",
        ["Uniform", "Small 5x5", "Snake Path", "Diag Stair"],
        {name: [lookup(sc, "200x200", name, "pushes_or_calls") for sc in scenarios_200] for name in algo_names},
        y_label="Total Pushes / Calls",
    )

    draw_grouped_bar_chart(
        os.path.join(charts_dir, "runtime_by_scenario_200x200.png"),
        "Mean Runtime by Scenario (200x200 Grid, Lower is Better)",
        ["Uniform", "Small 5x5", "Snake Path", "Diag Stair"],
        {name: [lookup(sc, "200x200", name, "mean_ms") for sc in scenarios_200] for name in algo_names},
        y_label="Mean Runtime (ms)",
    )
    print("Generated 4 charts in:", charts_dir)


if __name__ == "__main__":
    main()
