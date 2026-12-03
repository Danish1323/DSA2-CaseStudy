"""
test_flood_fill.py — Comprehensive unit tests covering:
- Normal cases (5x5 sample, small isolated shapes)
- Boundary cases (1x1 grid, corner/edge starts, target == new_color, all cells matching, no matching neighbor)
- Connectivity cases (4-neighbor vs 8-neighbor diagonal bridges)
- Adversarial / Stress cases (long narrow snake path, thin diagonal staircase, large uniform grid)
- Invalid input cases (empty grid, ragged rows, out-of-bounds start, invalid connectivity)
- Independent oracle invariant checks across all iterative algorithms
"""

import unittest

from src.flood_fill import (
    iterative_bfs_flood_fill,
    iterative_dfs_flood_fill,
    recursive_dfs_flood_fill,
    scanline_flood_fill,
)
from src.grid_utils import (
    copy_grid,
    make_checkerboard_grid,
    make_diagonal_staircase_grid,
    make_small_shapes_grid,
    make_snake_grid,
    make_uniform_grid,
)
from tests.oracle import verify_invariants

ALL_ALGORITHMS = [
    recursive_dfs_flood_fill,
    iterative_dfs_flood_fill,
    iterative_bfs_flood_fill,
    scanline_flood_fill,
]

ITERATIVE_ALGORITHMS = [
    iterative_dfs_flood_fill,
    iterative_bfs_flood_fill,
    scanline_flood_fill,
]


class TestFloodFillCorrectness(unittest.TestCase):
    def test_hand_worked_5x5_example(self):
        grid = [
            [1, 1, 1, 2, 2],
            [1, 1, 0, 2, 2],
            [1, 0, 0, 2, 3],
            [0, 0, 2, 2, 3],
            [0, 2, 2, 3, 3],
        ]
        expected = [
            [9, 9, 9, 2, 2],
            [9, 9, 0, 2, 2],
            [9, 0, 0, 2, 3],
            [0, 0, 2, 2, 3],
            [0, 2, 2, 3, 3],
        ]
        snapshot = copy_grid(grid)

        for algo in ALL_ALGORITHMS:
            with self.subTest(algo=algo.__name__):
                out, stats = algo(grid, 0, 0, 9, connectivity=4)
                self.assertEqual(out, expected)
                self.assertEqual(grid, snapshot, "Input grid must not be mutated")
                self.assertEqual(stats["cells_painted"], 6)
                verify_invariants(grid, out, 0, 0, 9, connectivity=4)

    def test_boundary_single_cell_grid(self):
        grid = [[5]]
        for algo in ALL_ALGORITHMS:
            with self.subTest(algo=algo.__name__):
                out, stats = algo(grid, 0, 0, 8, connectivity=4)
                self.assertEqual(out, [[8]])
                self.assertEqual(stats["cells_painted"], 1)

    def test_boundary_no_op_same_color(self):
        grid = [
            [2, 2, 1],
            [2, 1, 1],
            [0, 0, 1],
        ]
        for algo in ALL_ALGORITHMS:
            with self.subTest(algo=algo.__name__):
                out, stats = algo(grid, 0, 0, 2, connectivity=4)
                self.assertEqual(out, grid)
                self.assertEqual(stats["cells_painted"], 0)

    def test_boundary_no_matching_neighbors(self):
        # Checkerboard: starting cell has 0 matching 4-neighbors
        grid = make_checkerboard_grid(5, 5)
        for algo in ALL_ALGORITHMS:
            with self.subTest(algo=algo.__name__):
                out, stats = algo(grid, 2, 2, 7, connectivity=4)
                self.assertEqual(stats["cells_painted"], 1)
                self.assertEqual(out[2][2], 7)
                verify_invariants(grid, out, 2, 2, 7, connectivity=4)

    def test_boundary_all_cells_matching_small(self):
        grid = make_uniform_grid(10, 10, 4)
        for algo in ALL_ALGORITHMS:
            with self.subTest(algo=algo.__name__):
                out, stats = algo(grid, 9, 9, 3, connectivity=4)
                self.assertEqual(stats["cells_painted"], 100)
                self.assertEqual(out, make_uniform_grid(10, 10, 3))

    def test_four_vs_eight_neighbor_connectivity(self):
        # Diagonal bridge of 1s from (0,0) -> (1,1) -> (2,2)
        grid = [
            [1, 0, 0],
            [0, 1, 0],
            [0, 0, 1],
        ]
        for algo in ALL_ALGORITHMS:
            with self.subTest(algo=algo.__name__, mode="4-neighbor"):
                out4, stats4 = algo(grid, 0, 0, 9, connectivity=4)
                self.assertEqual(stats4["cells_painted"], 1)
                self.assertEqual(out4[1][1], 1)

            with self.subTest(algo=algo.__name__, mode="8-neighbor"):
                out8, stats8 = algo(grid, 0, 0, 9, connectivity=8)
                self.assertEqual(stats8["cells_painted"], 3)
                self.assertEqual(out8[0][0], 9)
                self.assertEqual(out8[1][1], 9)
                self.assertEqual(out8[2][2], 9)
                verify_invariants(grid, out8, 0, 0, 9, connectivity=8)

    def test_long_narrow_snake_path_and_recursion_limit(self):
        # 50x50 snake path has > 1200 connected cells in a single narrow corridor
        grid = make_snake_grid(50, 50)

        # Recursive DFS is expected to overflow the Python call stack on this deep path!
        with self.assertRaises(RecursionError):
            recursive_dfs_flood_fill(grid, 0, 0, 9, connectivity=4)

        # All iterative approaches must succeed and agree with the oracle!
        for algo in ITERATIVE_ALGORITHMS:
            with self.subTest(algo=algo.__name__):
                out, stats = algo(grid, 0, 0, 9, connectivity=4)
                verify_invariants(grid, out, 0, 0, 9, connectivity=4)
                self.assertGreater(stats["cells_painted"], 1200)

    def test_adversarial_diagonal_staircase(self):
        # Stresses Scanline Flood Fill (narrow 2-cell-wide diagonal steps)
        grid = make_diagonal_staircase_grid(30)
        for algo in ALL_ALGORITHMS:
            with self.subTest(algo=algo.__name__):
                out, stats = algo(grid, 0, 0, 5, connectivity=4)
                verify_invariants(grid, out, 0, 0, 5, connectivity=4)
                self.assertEqual(stats["cells_painted"], 59)

    def test_small_shape_inside_larger_grid(self):
        grid = make_small_shapes_grid(40, 40)
        for algo in ALL_ALGORITHMS:
            with self.subTest(algo=algo.__name__):
                out, stats = algo(grid, 20, 20, 8, connectivity=4)
                self.assertEqual(stats["cells_painted"], 25)
                verify_invariants(grid, out, 20, 20, 8, connectivity=4)

    def test_large_uniform_region_iterative_only(self):
        # 150x150 = 22,500 cells -> recursive DFS overflows, iterative succeeds
        grid = make_uniform_grid(150, 150, 0)
        with self.assertRaises(RecursionError):
            recursive_dfs_flood_fill(grid, 0, 0, 1, connectivity=4)

        outputs = []
        for algo in ITERATIVE_ALGORITHMS:
            with self.subTest(algo=algo.__name__):
                out, stats = algo(grid, 0, 0, 1, connectivity=4)
                self.assertEqual(stats["cells_painted"], 22500)
                outputs.append(out)

        self.assertEqual(outputs[0], outputs[1])
        self.assertEqual(outputs[1], outputs[2])


class TestFloodFillInvalidInputs(unittest.TestCase):
    def test_empty_grid_raises(self):
        for algo in ALL_ALGORITHMS:
            with self.assertRaises(ValueError):
                algo([], 0, 0, 1)

    def test_ragged_grid_raises(self):
        ragged = [[1, 1], [1]]
        for algo in ALL_ALGORITHMS:
            with self.assertRaises(ValueError):
                algo(ragged, 0, 0, 2)

    def test_out_of_bounds_start_raises(self):
        grid = [[1, 1], [1, 1]]
        for algo in ALL_ALGORITHMS:
            with self.assertRaises(IndexError):
                algo(grid, -1, 0, 2)
            with self.assertRaises(IndexError):
                algo(grid, 2, 0, 2)
            with self.assertRaises(IndexError):
                algo(grid, 0, 2, 2)

    def test_invalid_connectivity_raises(self):
        grid = [[1, 1], [1, 1]]
        for algo in ALL_ALGORITHMS:
            with self.assertRaises(ValueError):
                algo(grid, 0, 0, 2, connectivity=6)


if __name__ == "__main__":
    unittest.main(verbosity=2)
