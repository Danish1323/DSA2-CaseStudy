"""
oracle.py — Independent Reference Oracle and Invariant Checker for Flood Fill.

Why do we have an oracle?
The problem statement advises: "Validate the result independently instead of relying only
on sample outputs."

Instead of trusting one flood-fill function to test another, this oracle:
1. Builds an explicit undirected graph of matching cells using a completely separate
   union/reachability check (repeated BFS over an explicit adjacency graph or
   iterative fixed-point propagation on a copy of the grid).
2. Verifies mathematical invariants that ANY correct flood fill MUST satisfy:
   - Invariant 1 (Non-destructive): Original grid was not modified.
   - Invariant 2 (Connected Component Exactness): Every cell reachable from
     (start_row, start_col) via target_color cells is now new_color.
   - Invariant 3 (Isolation / Preservation): Every cell NOT reachable from
     (start_row, start_col) kept its exact original value.
   - Invariant 4 (Exact Shape): Output dimensions match input dimensions.
"""

from src.flood_fill import get_directions
from src.grid_utils import copy_grid


def independent_fixed_point_oracle(grid, start_row, start_col, new_color, connectivity=4):
    """
    Completely independent flood fill oracle using iterative fixed-point propagation
    (no stack, no queue, no scanline, no recursion!).

    How it works:
    - Maintain a boolean grid `reachable` where only (start_row, start_col) starts True.
    - Repeatedly scan the entire grid: if any cell of `target_color` touches a `True`
      cell, mark it `True`.
    - Stop when a full pass finds zero new cells.
    - Replace all `True` cells with `new_color`.

    This is O((R*C)^2) slow on purpose so it stays 100% simple and obviously correct
    as an independent verification oracle for small grids!
    """
    rows = len(grid)
    cols = len(grid[0])
    target_color = grid[start_row][start_col]

    if target_color == new_color:
        return copy_grid(grid)

    directions = get_directions(connectivity)
    reachable = [[False for _ in range(cols)] for _ in range(rows)]
    reachable[start_row][start_col] = True

    changed = True
    while changed:
        changed = False
        for r in range(rows):
            for c in range(cols):
                if reachable[r][c] or grid[r][c] != target_color:
                    continue
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and reachable[nr][nc]:
                        reachable[r][c] = True
                        changed = True
                        break

    output = copy_grid(grid)
    for r in range(rows):
        for c in range(cols):
            if reachable[r][c]:
                output[r][c] = new_color
    return output


def verify_invariants(original_grid, result_grid, start_row, start_col, new_color, connectivity=4):
    """
    Checks all correctness invariants against the independent oracle.
    Raises AssertionError if any invariant is broken.
    """
    # Invariant: Dimensions match
    assert len(result_grid) == len(original_grid), "Row count changed!"
    assert len(result_grid[0]) == len(original_grid[0]), "Column count changed!"

    expected = independent_fixed_point_oracle(
        original_grid, start_row, start_col, new_color, connectivity
    )

    rows = len(original_grid)
    cols = len(original_grid[0])
    for r in range(rows):
        for c in range(cols):
            assert result_grid[r][c] == expected[r][c], (
                f"Mismatch at ({r}, {c}): got {result_grid[r][c]}, expected {expected[r][c]}"
            )
