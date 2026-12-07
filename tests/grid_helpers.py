"""
grid_helpers.py — Test and benchmark grid generators (kept out of src/ so src/ stays tiny).
"""

from src.flood_fill import copy_grid


def make_uniform_grid(rows, cols, fill_value=0):
    """Creates a rows x cols grid filled with fill_value."""
    grid = []
    for _ in range(rows):
        grid.append([fill_value] * cols)
    return grid


def make_small_shapes_grid(rows, cols):
    """Creates a grid of 0s with a small 5x5 square of 1s in the center."""
    grid = make_uniform_grid(rows, cols, 0)
    center_r = rows // 2
    center_c = cols // 2
    for r in range(max(0, center_r - 2), min(rows, center_r + 3)):
        for c in range(max(0, center_c - 2), min(cols, center_c + 3)):
            grid[r][c] = 1
    return grid


def make_snake_grid(rows, cols):
    """Creates a winding 1-cell-wide serpentine corridor of 0s inside walls of 1s."""
    grid = make_uniform_grid(rows, cols, 1)
    for r in range(rows):
        if r % 2 == 0:
            for c in range(cols):
                grid[r][c] = 0
        else:
            if (r // 2) % 2 == 0:
                grid[r][cols - 1] = 0
            else:
                grid[r][0] = 0
    return grid


def make_diagonal_staircase_grid(size):
    """Creates a size x size grid with a narrow 2-cell-wide diagonal path of 0s."""
    grid = make_uniform_grid(size, size, 1)
    for i in range(size):
        grid[i][i] = 0
        if i + 1 < size:
            grid[i][i + 1] = 0
    return grid


def make_checkerboard_grid(rows, cols):
    """Creates an alternating 0/1 checkerboard."""
    grid = []
    for r in range(rows):
        row = []
        for c in range(cols):
            row.append((r + c) % 2)
        grid.append(row)
    return grid


def count_changed_cells(before_grid, after_grid):
    """Counts how many cells differ between before_grid and after_grid."""
    changed = 0
    for r in range(len(before_grid)):
        for c in range(len(before_grid[0])):
            if before_grid[r][c] != after_grid[r][c]:
                changed += 1
    return changed
