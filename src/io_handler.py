"""
io_handler.py — Handles reading grids from files, saving outputs, and running a simple CLI demo.

Algorithm logic lives in flood_fill.py; file I/O lives here so both stay clean and modular.
"""

import json
from src.flood_fill import (
    iterative_bfs_flood_fill,
    iterative_dfs_flood_fill,
    recursive_dfs_flood_fill,
    scanline_flood_fill,
)
from src.grid_utils import format_grid


def load_grid_from_txt(filepath):
    """
    Loads a 2D integer grid from a plain text file (space-separated integers per line).
    Empty lines are ignored.
    """
    grid = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            stripped = line.strip()
            if not stripped:
                continue
            row = [int(token) for token in stripped.split()]
            grid.append(row)
    return grid


def save_grid_to_txt(grid, filepath):
    """Saves a 2D grid to a plain text file."""
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(format_grid(grid) + "\n")


def load_case_from_json(filepath):
    """
    Loads a test case dictionary from JSON:
    { "grid": [...], "start_row": int, "start_col": int, "new_color": int, "connectivity": 4 }
    """
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def main():
    """Simple interactive/demonstration entry point showing all four methods on a tiny 5x5 grid."""
    sample_grid = [
        [1, 1, 1, 2, 2],
        [1, 1, 0, 2, 2],
        [1, 0, 0, 2, 3],
        [0, 0, 2, 2, 3],
        [0, 2, 2, 3, 3],
    ]
    start_row, start_col, new_color = 0, 0, 9

    print("=== Original 5x5 Grid ===")
    print(format_grid(sample_grid))
    print(f"\nFlood filling from ({start_row}, {start_col}) with color {new_color} (4-neighbor):\n")

    algorithms = [
        ("Recursive DFS (Baseline)", recursive_dfs_flood_fill),
        ("Iterative DFS (Explicit Stack)", iterative_dfs_flood_fill),
        ("Iterative BFS (Explicit Queue)", iterative_bfs_flood_fill),
        ("Scanline Flood Fill (Optimized)", scanline_flood_fill),
    ]

    for name, func in algorithms:
        filled_grid, stats = func(sample_grid, start_row, start_col, new_color, connectivity=4)
        print(f"--- {name} ---")
        print(format_grid(filled_grid))
        print(f"Stats: {stats}\n")


if __name__ == "__main__":
    main()
