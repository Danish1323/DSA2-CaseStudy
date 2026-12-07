"""
oracle.py — Independent Reference Oracle and Invariant Checker for Flood Fill.

Uses simple fixed-point propagation (no stack, queue, scanline, or recursion)
so we can verify our fast algorithms independently.
"""

from src.flood_fill import copy_grid, get_neighbors


def independent_fixed_point_oracle(grid, start_row, start_col, new_color, connectivity=4):
    """
    Finds all reachable cells by repeatedly scanning the grid until nothing changes.
    """
    rows = len(grid)
    cols = len(grid[0])
    target_color = grid[start_row][start_col]

    if target_color == new_color:
        return copy_grid(grid)

    reachable = [[False] * cols for _ in range(rows)]
    reachable[start_row][start_col] = True

    changed = True
    while changed:
        changed = False
        for r in range(rows):
            for c in range(cols):
                if reachable[r][c] or grid[r][c] != target_color:
                    continue
                for nr, nc in get_neighbors(r, c, connectivity):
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
    """Asserts dimensions match and every cell agrees with the independent oracle."""
    assert len(result_grid) == len(original_grid), "Row count changed!"
    assert len(result_grid[0]) == len(original_grid[0]), "Column count changed!"

    expected = independent_fixed_point_oracle(
        original_grid, start_row, start_col, new_color, connectivity
    )

    for r in range(len(original_grid)):
        for c in range(len(original_grid[0])):
            assert result_grid[r][c] == expected[r][c], (
                f"Mismatch at ({r}, {c}): got {result_grid[r][c]}, expected {expected[r][c]}"
            )
