"""
grid_utils.py — Helper functions for creating, validating, copying, and printing 2D grids.

Kept separate from flood_fill.py so algorithm logic stays clean and easy to read.
"""

from collections import deque


def validate_grid_and_start(grid, start_row, start_col, connectivity=4):
    """
    Checks that all inputs follow our rules before running flood fill.

    Rules (invariants):
    1. grid must be a non-empty list of non-empty lists (a 2D rectangle).
    2. Every row must have the exact same number of columns.
    3. start_row and start_col must be valid integers inside the grid.
    4. connectivity must be either 4 or 8.
    """
    if not isinstance(grid, list) or len(grid) == 0:
        raise ValueError("Grid must be a non-empty 2D list.")

    if not isinstance(grid[0], list) or len(grid[0]) == 0:
        raise ValueError("Grid rows must be non-empty lists.")

    num_rows = len(grid)
    num_cols = len(grid[0])

    for r in range(num_rows):
        if not isinstance(grid[r], list) or len(grid[r]) != num_cols:
            raise ValueError("All rows in the grid must have the same length.")

    if not isinstance(start_row, int) or not isinstance(start_col, int):
        raise TypeError("start_row and start_col must be integers.")

    if start_row < 0 or start_row >= num_rows or start_col < 0 or start_col >= num_cols:
        raise IndexError(
            f"Start position ({start_row}, {start_col}) is out of bounds "
            f"for a {num_rows}x{num_cols} grid."
        )

    if connectivity not in (4, 8):
        raise ValueError("connectivity must be 4 (up/down/left/right) or 8 (includes diagonals).")


def copy_grid(grid):
    """Makes an independent copy of a 2D list so original input is never modified."""
    return [row[:] for row in grid]


def format_grid(grid):
    """Returns a neat string representation of a 2D grid for printing."""
    lines = []
    for row in grid:
        lines.append(" ".join(str(cell) for cell in row))
    return "\n".join(lines)


def make_uniform_grid(rows, cols, fill_value=0):
    """Creates a rows x cols grid where every cell has the same fill_value."""
    return [[fill_value for _ in range(cols)] for _ in range(rows)]


def make_small_shapes_grid(rows, cols):
    """
    Creates a grid with a background of 0s and small isolated shapes (value 1)
    to test flood fill on small regions inside a large image.
    """
    grid = make_uniform_grid(rows, cols, 0)
    # Place a small 5x5 square of 1s near the center (if grid is large enough)
    center_r = rows // 2
    center_c = cols // 2
    for r in range(max(0, center_r - 2), min(rows, center_r + 3)):
        for c in range(max(0, center_c - 2), min(cols, center_c + 3)):
            grid[r][c] = 1
    return grid


def make_snake_grid(rows, cols):
    """
    Creates a grid with a long, winding narrow path of 0s (separated by walls of 1s).
    This creates a very deep single path — great for crashing recursive flood fill
    and testing long narrow paths!
    """
    grid = make_uniform_grid(rows, cols, 1)
    for r in range(rows):
        if r % 2 == 0:
            # Open the entire even row as a path
            for c in range(cols):
                grid[r][c] = 0
        else:
            # Odd row is a wall except one connector cell alternating right/left
            if (r // 2) % 2 == 0:
                grid[r][cols - 1] = 0
            else:
                grid[r][0] = 0
    return grid


def make_diagonal_staircase_grid(size):
    """
    Creates a size x size grid with a thin 1-cell-wide diagonal-staircase path of 0s
    surrounded by 1s. Each row has at most 2 connected 0-cells!
    This stresses Scanline Flood Fill (no wide horizontal spans to optimize).
    """
    grid = make_uniform_grid(size, size, 1)
    for i in range(size):
        grid[i][i] = 0
        if i + 1 < size:
            grid[i][i + 1] = 0
    return grid


def make_checkerboard_grid(rows, cols):
    """Creates a checkerboard of 0s and 1s (each 4-connected region is just 1 cell)."""
    return [[(r + c) % 2 for c in range(cols)] for r in range(rows)]


def count_connected_component_size(grid, start_row, start_col, connectivity=4):
    """
    Counts how many cells belong to the connected region starting at (start_row, start_col).
    Useful for checking invariants in tests and benchmarks.
    """
    rows = len(grid)
    cols = len(grid[0])
    target = grid[start_row][start_col]
    visited = set()
    queue = deque([(start_row, start_col)])
    visited.add((start_row, start_col))

    if connectivity == 4:
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    else:
        directions = [
            (-1, 0), (1, 0), (0, -1), (0, 1),
            (-1, -1), (-1, 1), (1, -1), (1, 1),
        ]

    while queue:
        r, c = queue.popleft()
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if (nr, nc) not in visited and grid[nr][nc] == target:
                    visited.add((nr, nc))
                    queue.append((nr, nc))
    return len(visited)
