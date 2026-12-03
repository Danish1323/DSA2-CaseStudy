"""
flood_fill.py — Beginner-friendly implementations of four Flood Fill algorithms.

Algorithms included:
1. recursive_dfs_flood_fill   -> Baseline / direct method (uses Python call stack)
2. iterative_dfs_flood_fill   -> Primary iterative method using an explicit Stack (list)
3. iterative_bfs_flood_fill   -> Primary iterative method using an explicit Queue (deque)
4. scanline_flood_fill        -> Alternative / optimized method for large uniform regions

All functions follow the exact same interface:
- They return (new_grid, stats) where:
  - new_grid is a filled copy of the input grid (original grid is untouched)
  - stats is a dictionary tracking operation counts so we can measure work fairly!
"""

from collections import deque
from src.grid_utils import copy_grid, validate_grid_and_start


def get_directions(connectivity):
    """Returns neighbor coordinate offsets for 4-neighbor or 8-neighbor connectivity."""
    if connectivity == 4:
        # Up, Down, Left, Right
        return [(-1, 0), (1, 0), (0, -1), (0, 1)]
    # 8-neighbor: 4 cardinal directions + 4 diagonals
    return [
        (-1, 0), (1, 0), (0, -1), (0, 1),
        (-1, -1), (-1, 1), (1, -1), (1, 1),
    ]


def recursive_dfs_flood_fill(grid, start_row, start_col, new_color, connectivity=4):
    """
    Baseline Method: Recursive Depth-First Search (DFS) Flood Fill.

    WARNING: On large connected regions (roughly > 900-1000 cells deep),
    Python's call stack will overflow and raise RecursionError!
    """
    validate_grid_and_start(grid, start_row, start_col, connectivity)
    result = copy_grid(grid)
    target_color = result[start_row][start_col]

    stats = {
        "cells_painted": 0,
        "pushes_or_calls": 0,
        "neighbor_checks": 0,
        "max_frontier_size": 0,
    }

    # Edge case: if target color is already the new color, nothing to change!
    if target_color == new_color:
        return result, stats

    rows = len(result)
    cols = len(result[0])
    directions = get_directions(connectivity)

    def dfs(r, c, depth):
        stats["pushes_or_calls"] += 1
        if depth > stats["max_frontier_size"]:
            stats["max_frontier_size"] = depth

        # Base case 1: out of grid bounds
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return
        # Base case 2: cell does not match the original target color
        if result[r][c] != target_color:
            return

        # Paint the cell
        result[r][c] = new_color
        stats["cells_painted"] += 1

        # Visit all neighbors recursively
        for dr, dc in directions:
            stats["neighbor_checks"] += 1
            dfs(r + dr, c + dc, depth + 1)

    dfs(start_row, start_col, 1)
    return result, stats


def iterative_dfs_flood_fill(grid, start_row, start_col, new_color, connectivity=4):
    """
    Primary Iterative Method (Stack): Iterative DFS using an explicit Python list as a Stack.

    Avoids RecursionError by storing pending cells in heap memory (a list)
    instead of the Python call stack.
    """
    validate_grid_and_start(grid, start_row, start_col, connectivity)
    result = copy_grid(grid)
    target_color = result[start_row][start_col]

    stats = {
        "cells_painted": 0,
        "pushes_or_calls": 0,
        "neighbor_checks": 0,
        "max_frontier_size": 0,
    }

    if target_color == new_color:
        return result, stats

    rows = len(result)
    cols = len(result[0])
    directions = get_directions(connectivity)

    # Paint before pushing so we never push the same cell twice!
    result[start_row][start_col] = new_color
    stats["cells_painted"] += 1

    stack = [(start_row, start_col)]
    stats["pushes_or_calls"] += 1
    stats["max_frontier_size"] = 1

    while stack:
        if len(stack) > stats["max_frontier_size"]:
            stats["max_frontier_size"] = len(stack)

        r, c = stack.pop()

        for dr, dc in directions:
            stats["neighbor_checks"] += 1
            nr = r + dr
            nc = c + dc
            if 0 <= nr < rows and 0 <= nc < cols and result[nr][nc] == target_color:
                result[nr][nc] = new_color
                stats["cells_painted"] += 1
                stack.append((nr, nc))
                stats["pushes_or_calls"] += 1

    return result, stats


def iterative_bfs_flood_fill(grid, start_row, start_col, new_color, connectivity=4):
    """
    Primary Iterative Method (Queue): Iterative BFS using collections.deque as a Queue.

    Expands outward wave-by-wave (ring-by-ring) from the starting cell.
    Using deque.popleft() gives O(1) removal from the front of the queue.
    """
    validate_grid_and_start(grid, start_row, start_col, connectivity)
    result = copy_grid(grid)
    target_color = result[start_row][start_col]

    stats = {
        "cells_painted": 0,
        "pushes_or_calls": 0,
        "neighbor_checks": 0,
        "max_frontier_size": 0,
    }

    if target_color == new_color:
        return result, stats

    rows = len(result)
    cols = len(result[0])
    directions = get_directions(connectivity)

    # Paint before enqueueing so the same cell is never added twice!
    result[start_row][start_col] = new_color
    stats["cells_painted"] += 1

    queue = deque([(start_row, start_col)])
    stats["pushes_or_calls"] += 1
    stats["max_frontier_size"] = 1

    while queue:
        if len(queue) > stats["max_frontier_size"]:
            stats["max_frontier_size"] = len(queue)

        r, c = queue.popleft()

        for dr, dc in directions:
            stats["neighbor_checks"] += 1
            nr = r + dr
            nc = c + dc
            if 0 <= nr < rows and 0 <= nc < cols and result[nr][nc] == target_color:
                result[nr][nc] = new_color
                stats["cells_painted"] += 1
                queue.append((nr, nc))
                stats["pushes_or_calls"] += 1

    return result, stats


def scanline_flood_fill(grid, start_row, start_col, new_color, connectivity=4):
    """
    Alternative / Optimized Method: Scanline Flood Fill (using an explicit Stack).

    Instead of pushing every single pixel onto the stack, this algorithm:
    1. Pops one seed pixel (r, c).
    2. Finds the entire continuous horizontal segment [left..right] of target_color on row r.
    3. Paints that entire horizontal segment at once.
    4. Checks the row above (r - 1) and row below (r + 1) along that segment,
       pushing ONLY ONE seed per continuous matching span!

    For 8-neighbor connectivity, it expands the scan check by 1 column on the left and right
    (left - 1 to right + 1) so diagonal neighbors on adjacent rows are also discovered.
    """
    validate_grid_and_start(grid, start_row, start_col, connectivity)
    result = copy_grid(grid)
    target_color = result[start_row][start_col]

    stats = {
        "cells_painted": 0,
        "pushes_or_calls": 0,
        "neighbor_checks": 0,
        "max_frontier_size": 0,
    }

    if target_color == new_color:
        return result, stats

    rows = len(result)
    cols = len(result[0])

    stack = [(start_row, start_col)]
    stats["pushes_or_calls"] += 1
    stats["max_frontier_size"] = 1

    while stack:
        if len(stack) > stats["max_frontier_size"]:
            stats["max_frontier_size"] = len(stack)

        r, c = stack.pop()

        # This seed might already have been painted by another span
        if result[r][c] != target_color:
            continue

        # Step 1: Move left as far as possible on row r
        left = c
        while left > 0 and result[r][left - 1] == target_color:
            stats["neighbor_checks"] += 1
            left -= 1

        # Step 2: Move right as far as possible on row r
        right = c
        while right < cols - 1 and result[r][right + 1] == target_color:
            stats["neighbor_checks"] += 1
            right += 1

        # Step 3: Paint the whole horizontal span from left to right
        row_data = result[r]
        for col_idx in range(left, right + 1):
            row_data[col_idx] = new_color
            stats["cells_painted"] += 1

        # Step 4: Determine column range to inspect on adjacent rows
        if connectivity == 4:
            scan_start = left
            scan_end = right
        else:
            # 8-neighbor connectivity can step diagonally to left-1 and right+1
            scan_start = max(0, left - 1)
            scan_end = min(cols - 1, right + 1)

        # Step 5: Scan the row above (r - 1) and row below (r + 1) for new spans
        for adj_r in (r - 1, r + 1):
            if 0 <= adj_r < rows:
                adj_row_data = result[adj_r]
                in_span = False
                for col_idx in range(scan_start, scan_end + 1):
                    stats["neighbor_checks"] += 1
                    if adj_row_data[col_idx] == target_color:
                        if not in_span:
                            # Found the start of a new span -> push only 1 seed!
                            stack.append((adj_r, col_idx))
                            stats["pushes_or_calls"] += 1
                            in_span = True
                    else:
                        in_span = False

    return result, stats
