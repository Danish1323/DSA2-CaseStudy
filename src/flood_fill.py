"""
flood_fill.py — Beginner-Friendly Flood Fill Implementations (Case Study No. 124)

All 4 algorithms live cleanly in this single file:
1. recursive_dfs_flood_fill  -> Baseline (uses Python call stack, crashes on big grids)
2. iterative_dfs_flood_fill  -> Uses an explicit Python list as a Stack (LIFO)
3. iterative_bfs_flood_fill  -> Uses collections.deque as a Queue (FIFO)
4. scanline_flood_fill       -> Optimized method (paints whole horizontal lines at once)

Design rule followed:
- Pure algorithm functions (Sections 1 & 2) do NO printing or file I/O.
- Input/Output and demo printing live cleanly at the bottom (Section 3).
"""

from collections import deque


# ==============================================================================
# SECTION 1: Input Validation & Grid Copying Helpers
# ==============================================================================

def validate_inputs(grid, start_row, start_col, connectivity):
    """Checks that the grid, start coordinates, and connectivity mode are valid."""
    if not isinstance(grid, list) or len(grid) == 0:
        raise ValueError("Grid must be a non-empty 2D list.")

    if not isinstance(grid[0], list) or len(grid[0]) == 0:
        raise ValueError("Grid rows must be non-empty lists.")

    num_rows = len(grid)
    num_cols = len(grid[0])

    for row in grid:
        if not isinstance(row, list) or len(row) != num_cols:
            raise ValueError("All rows in the grid must have the same length.")

    if not isinstance(start_row, int) or not isinstance(start_col, int):
        raise TypeError("start_row and start_col must be integers.")

    if start_row < 0 or start_row >= num_rows or start_col < 0 or start_col >= num_cols:
        raise IndexError("Start position is outside the grid.")

    if connectivity != 4 and connectivity != 8:
        raise ValueError("connectivity must be 4 or 8.")


def copy_grid(grid):
    """Creates a separate copy of a 2D grid so the original grid stays unchanged."""
    new_grid = []
    for row in grid:
        new_grid.append(row[:])
    return new_grid


def get_neighbors(r, c, connectivity):
    """Returns neighbor coordinates around (r, c) for 4-neighbor or 8-neighbor mode."""
    # Up, Down, Left, Right
    neighbors = [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]
    if connectivity == 8:
        # Add the 4 diagonal corners
        neighbors.append((r - 1, c - 1))
        neighbors.append((r - 1, c + 1))
        neighbors.append((r + 1, c - 1))
        neighbors.append((r + 1, c + 1))
    return neighbors


# ==============================================================================
# SECTION 2: Flood Fill Algorithms (Pure Logic — No Printing or File I/O)
# ==============================================================================

def recursive_dfs_flood_fill(grid, start_row, start_col, new_color, connectivity=4):
    """Baseline: Recursive DFS. Simple, but crashes with RecursionError on large grids."""
    validate_inputs(grid, start_row, start_col, connectivity)
    result = copy_grid(grid)
    target_color = result[start_row][start_col]

    if target_color == new_color:
        return result

    rows = len(result)
    cols = len(result[0])

    def dfs(r, c):
        # Stop if outside the grid or color does not match target_color
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return
        if result[r][c] != target_color:
            return

        # Paint current cell, then recursively visit all neighbors
        result[r][c] = new_color
        for nr, nc in get_neighbors(r, c, connectivity):
            dfs(nr, nc)

    dfs(start_row, start_col)
    return result


def iterative_dfs_flood_fill(grid, start_row, start_col, new_color, connectivity=4):
    """Primary Iterative (Stack): Uses a Python list stack to avoid RecursionError."""
    validate_inputs(grid, start_row, start_col, connectivity)
    result = copy_grid(grid)
    target_color = result[start_row][start_col]

    if target_color == new_color:
        return result

    rows = len(result)
    cols = len(result[0])

    # Paint before pushing so the same cell is never pushed twice
    result[start_row][start_col] = new_color
    stack = [(start_row, start_col)]

    while stack:
        r, c = stack.pop()
        for nr, nc in get_neighbors(r, c, connectivity):
            if 0 <= nr < rows and 0 <= nc < cols and result[nr][nc] == target_color:
                result[nr][nc] = new_color
                stack.append((nr, nc))

    return result


def iterative_bfs_flood_fill(grid, start_row, start_col, new_color, connectivity=4):
    """Primary Iterative (Queue): Uses collections.deque for O(1) FIFO wave expansion."""
    validate_inputs(grid, start_row, start_col, connectivity)
    result = copy_grid(grid)
    target_color = result[start_row][start_col]

    if target_color == new_color:
        return result

    rows = len(result)
    cols = len(result[0])

    # Paint before adding to queue so the same cell is never added twice
    result[start_row][start_col] = new_color
    queue = deque([(start_row, start_col)])

    while queue:
        r, c = queue.popleft()
        for nr, nc in get_neighbors(r, c, connectivity):
            if 0 <= nr < rows and 0 <= nc < cols and result[nr][nc] == target_color:
                result[nr][nc] = new_color
                queue.append((nr, nc))

    return result


def scanline_flood_fill(grid, start_row, start_col, new_color, connectivity=4):
    """Optimized Alternative: Paints entire horizontal segments and pushes 1 seed per span."""
    validate_inputs(grid, start_row, start_col, connectivity)
    result = copy_grid(grid)
    target_color = result[start_row][start_col]

    if target_color == new_color:
        return result

    rows = len(result)
    cols = len(result[0])
    stack = [(start_row, start_col)]

    while stack:
        r, c = stack.pop()

        # Skip if another horizontal segment already painted this cell
        if result[r][c] != target_color:
            continue

        # 1. Walk left and right to find the full horizontal line of target_color
        left = c
        while left > 0 and result[r][left - 1] == target_color:
            left -= 1

        right = c
        while right < cols - 1 and result[r][right + 1] == target_color:
            right += 1

        # 2. Paint the entire horizontal line at once
        for col_idx in range(left, right + 1):
            result[r][col_idx] = new_color

        # 3. Choose column range to scan on the rows above and below
        if connectivity == 4:
            scan_start = left
            scan_end = right
        else:
            # 8-neighbor can step diagonally 1 column past left and right
            scan_start = max(0, left - 1)
            scan_end = min(cols - 1, right + 1)

        # 4. Check row above (r - 1) and row below (r + 1), pushing 1 seed per span
        for adj_r in (r - 1, r + 1):
            if 0 <= adj_r < rows:
                in_span = False
                for col_idx in range(scan_start, scan_end + 1):
                    if result[adj_r][col_idx] == target_color:
                        if not in_span:
                            stack.append((adj_r, col_idx))
                            in_span = True
                    else:
                        in_span = False

    return result


# ==============================================================================
# SECTION 3: Input / Output & Demo Runner (Separated from Algorithm Logic)
# ==============================================================================

def print_grid(grid):
    """Prints a 2D grid cleanly row by row."""
    for row in grid:
        line = ""
        for cell in row:
            line += str(cell) + " "
        print(line.strip())


def load_grid_from_txt(filepath):
    """Reads a space-separated 2D integer grid from a text file."""
    grid = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            stripped = line.strip()
            if stripped:
                row = []
                for token in stripped.split():
                    row.append(int(token))
                grid.append(row)
    return grid


def save_grid_to_txt(grid, filepath):
    """Saves a 2D grid to a text file."""
    with open(filepath, "w", encoding="utf-8") as f:
        for row in grid:
            tokens = []
            for cell in row:
                tokens.append(str(cell))
            f.write(" ".join(tokens) + "\n")


def main():
    """Runs all 4 flood fill methods on a small 5x5 example grid."""
    sample_grid = [
        [1, 1, 1, 2, 2],
        [1, 1, 0, 2, 2],
        [1, 0, 0, 2, 3],
        [0, 0, 2, 2, 3],
        [0, 2, 2, 3, 3],
    ]
    start_row, start_col, new_color = 0, 0, 9

    print("=== Original 5x5 Grid ===")
    print_grid(sample_grid)
    print(f"\nFlood filling from ({start_row}, {start_col}) with color {new_color} (4-neighbor):\n")

    methods = [
        ("Recursive DFS (Baseline)", recursive_dfs_flood_fill),
        ("Iterative DFS (Explicit Stack)", iterative_dfs_flood_fill),
        ("Iterative BFS (Explicit Queue)", iterative_bfs_flood_fill),
        ("Scanline Flood Fill (Optimized)", scanline_flood_fill),
    ]

    for name, func in methods:
        filled = func(sample_grid, start_row, start_col, new_color, connectivity=4)
        print(f"--- {name} ---")
        print_grid(filled)
        print()


if __name__ == "__main__":
    main()
