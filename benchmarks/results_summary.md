# Benchmark Results Summary (Case Study No. 124)

## Hardware & Software Context

- **timestamp**: `2026-12-03 11:57:01`
- **os**: `Darwin 27.2.0 (arm64)`
- **processor**: `arm`
- **cpu_cores**: `10`
- **python_version**: `3.14.3`
- **recursion_limit**: `1000`
- **Repeats per configuration**: `5`

## Summary Table

| Scenario | Grid Size | Algorithm | Status | Mean (ms) | Median (ms) | Stdev (ms) | Peak Mem (KB) | Cells Painted | Pushes/Calls | Max Frontier |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| Uniform Region | 20x20 | Recursive DFS (Baseline) | OK | 1.79 | 1.44 | 0.82 | 25.5 | 400 | 1,601 | 401 |
| Uniform Region | 20x20 | Iterative DFS (Stack) | OK | 0.27 | 0.24 | 0.05 | 6.7 | 400 | 400 | 191 |
| Uniform Region | 20x20 | Iterative BFS (Queue) | OK | 0.22 | 0.22 | 0.00 | 4.6 | 400 | 400 | 20 |
| Uniform Region | 20x20 | Scanline (Optimized) | OK | 0.11 | 0.10 | 0.00 | 3.4 | 400 | 20 | 1 |
| Uniform Region | 50x50 | Recursive DFS (Baseline) | RecursionError | — | — | — | — | — | — | — |
| Uniform Region | 50x50 | Iterative DFS (Stack) | OK | 1.45 | 1.28 | 0.39 | 43.4 | 2,500 | 2,500 | 1,226 |
| Uniform Region | 50x50 | Iterative BFS (Queue) | OK | 1.21 | 1.20 | 0.02 | 21.2 | 2,500 | 2,500 | 50 |
| Uniform Region | 50x50 | Scanline (Optimized) | OK | 0.54 | 0.50 | 0.06 | 20.0 | 2,500 | 50 | 1 |
| Uniform Region | 100x100 | Recursive DFS (Baseline) | RecursionError | — | — | — | — | — | — | — |
| Uniform Region | 100x100 | Iterative DFS (Stack) | OK | 7.53 | 7.55 | 0.21 | 317.8 | 10,000 | 10,000 | 4,951 |
| Uniform Region | 100x100 | Iterative BFS (Queue) | OK | 4.78 | 4.81 | 0.10 | 82.0 | 10,000 | 10,000 | 100 |
| Uniform Region | 100x100 | Scanline (Optimized) | OK | 1.97 | 1.94 | 0.08 | 80.2 | 10,000 | 100 | 1 |
| Uniform Region | 200x200 | Recursive DFS (Baseline) | RecursionError | — | — | — | — | — | — | — |
| Uniform Region | 200x200 | Iterative DFS (Stack) | OK | 34.30 | 34.36 | 0.48 | 1611.1 | 40,000 | 40,000 | 19,901 |
| Uniform Region | 200x200 | Iterative BFS (Queue) | OK | 19.61 | 19.57 | 0.41 | 323.6 | 40,000 | 40,000 | 200 |
| Uniform Region | 200x200 | Scanline (Optimized) | OK | 7.67 | 7.63 | 0.31 | 320.8 | 40,000 | 200 | 1 |
| Uniform Region | 400x400 | Recursive DFS (Baseline) | RecursionError | — | — | — | — | — | — | — |
| Uniform Region | 400x400 | Iterative DFS (Stack) | OK | 455.31 | 455.63 | 2.59 | 8616.8 | 160,000 | 160,000 | 79,801 |
| Uniform Region | 400x400 | Iterative BFS (Queue) | OK | 232.02 | 232.11 | 0.88 | 1281.3 | 160,000 | 160,000 | 400 |
| Uniform Region | 400x400 | Scanline (Optimized) | OK | 35.15 | 34.74 | 0.76 | 1270.8 | 160,000 | 400 | 1 |
| Uniform Region | 600x600 | Recursive DFS (Baseline) | RecursionError | — | — | — | — | — | — | — |
| Uniform Region | 600x600 | Iterative DFS (Stack) | OK | 1177.52 | 1176.32 | 7.02 | 21791.9 | 360,000 | 360,000 | 179,701 |
| Uniform Region | 600x600 | Iterative BFS (Queue) | OK | 805.18 | 804.50 | 3.92 | 2870.9 | 360,000 | 360,000 | 600 |
| Uniform Region | 600x600 | Scanline (Optimized) | OK | 81.89 | 82.41 | 1.34 | 2846.3 | 360,000 | 600 | 1 |
| Small Shape (5x5) | 100x100 | Recursive DFS (Baseline) | OK | 0.06 | 0.06 | 0.00 | 84.8 | 25 | 101 | 21 |
| Small Shape (5x5) | 100x100 | Iterative DFS (Stack) | OK | 0.04 | 0.04 | 0.01 | 82.1 | 25 | 25 | 9 |
| Small Shape (5x5) | 100x100 | Iterative BFS (Queue) | OK | 0.03 | 0.03 | 0.00 | 81.0 | 25 | 25 | 10 |
| Small Shape (5x5) | 100x100 | Scanline (Optimized) | OK | 0.03 | 0.03 | 0.00 | 80.2 | 25 | 5 | 2 |
| Small Shape (5x5) | 200x200 | Recursive DFS (Baseline) | OK | 0.12 | 0.11 | 0.02 | 325.4 | 25 | 101 | 21 |
| Small Shape (5x5) | 200x200 | Iterative DFS (Stack) | OK | 0.09 | 0.09 | 0.02 | 322.7 | 25 | 25 | 9 |
| Small Shape (5x5) | 200x200 | Iterative BFS (Queue) | OK | 0.07 | 0.07 | 0.00 | 321.6 | 25 | 25 | 10 |
| Small Shape (5x5) | 200x200 | Scanline (Optimized) | OK | 0.07 | 0.06 | 0.01 | 320.8 | 25 | 5 | 2 |
| Small Shape (5x5) | 400x400 | Recursive DFS (Baseline) | OK | 0.76 | 0.31 | 0.99 | 1274.5 | 25 | 101 | 21 |
| Small Shape (5x5) | 400x400 | Iterative DFS (Stack) | OK | 0.19 | 0.18 | 0.01 | 1271.8 | 25 | 25 | 9 |
| Small Shape (5x5) | 400x400 | Iterative BFS (Queue) | OK | 0.18 | 0.17 | 0.01 | 1271.6 | 25 | 25 | 10 |
| Small Shape (5x5) | 400x400 | Scanline (Optimized) | OK | 0.18 | 0.18 | 0.01 | 1270.8 | 25 | 5 | 2 |
| Small Shape (5x5) | 600x600 | Recursive DFS (Baseline) | OK | 0.65 | 0.36 | 0.58 | 2849.9 | 25 | 101 | 21 |
| Small Shape (5x5) | 600x600 | Iterative DFS (Stack) | OK | 0.40 | 0.34 | 0.10 | 2848.2 | 25 | 25 | 9 |
| Small Shape (5x5) | 600x600 | Iterative BFS (Queue) | OK | 0.31 | 0.31 | 0.01 | 2847.1 | 25 | 25 | 10 |
| Small Shape (5x5) | 600x600 | Scanline (Optimized) | OK | 0.30 | 0.30 | 0.00 | 2846.3 | 25 | 5 | 2 |
| Long Snake Path | 20x20 | Recursive DFS (Baseline) | OK | 0.33 | 0.33 | 0.01 | 13.6 | 210 | 841 | 211 |
| Long Snake Path | 20x20 | Iterative DFS (Stack) | OK | 0.17 | 0.17 | 0.00 | 3.9 | 210 | 210 | 1 |
| Long Snake Path | 20x20 | Iterative BFS (Queue) | OK | 0.10 | 0.10 | 0.00 | 4.1 | 210 | 210 | 1 |
| Long Snake Path | 20x20 | Scanline (Optimized) | OK | 0.06 | 0.06 | 0.00 | 3.4 | 210 | 20 | 1 |
| Long Snake Path | 50x50 | Recursive DFS (Baseline) | RecursionError | — | — | — | — | — | — | — |
| Long Snake Path | 50x50 | Iterative DFS (Stack) | OK | 1.05 | 1.04 | 0.02 | 20.8 | 1,275 | 1,275 | 1 |
| Long Snake Path | 50x50 | Iterative BFS (Queue) | OK | 0.66 | 0.66 | 0.01 | 20.7 | 1,275 | 1,275 | 1 |
| Long Snake Path | 50x50 | Scanline (Optimized) | OK | 0.30 | 0.30 | 0.01 | 20.0 | 1,275 | 50 | 1 |
| Long Snake Path | 100x100 | Recursive DFS (Baseline) | RecursionError | — | — | — | — | — | — | — |
| Long Snake Path | 100x100 | Iterative DFS (Stack) | OK | 4.05 | 4.04 | 0.03 | 82.9 | 5,050 | 5,050 | 1 |
| Long Snake Path | 100x100 | Iterative BFS (Queue) | OK | 2.61 | 2.60 | 0.04 | 81.0 | 5,050 | 5,050 | 1 |
| Long Snake Path | 100x100 | Scanline (Optimized) | OK | 1.05 | 1.04 | 0.03 | 80.2 | 5,050 | 100 | 1 |
| Long Snake Path | 200x200 | Recursive DFS (Baseline) | RecursionError | — | — | — | — | — | — | — |
| Long Snake Path | 200x200 | Iterative DFS (Stack) | OK | 16.12 | 16.08 | 0.17 | 323.4 | 20,100 | 20,100 | 1 |
| Long Snake Path | 200x200 | Iterative BFS (Queue) | OK | 10.25 | 10.27 | 0.12 | 321.6 | 20,100 | 20,100 | 1 |
| Long Snake Path | 200x200 | Scanline (Optimized) | OK | 3.95 | 3.93 | 0.10 | 320.8 | 20,100 | 200 | 1 |
| Diagonal Staircase | 50x50 | Recursive DFS (Baseline) | OK | 0.14 | 0.14 | 0.01 | 26.7 | 99 | 397 | 100 |
| Diagonal Staircase | 50x50 | Iterative DFS (Stack) | OK | 0.10 | 0.09 | 0.01 | 21.2 | 99 | 99 | 1 |
| Diagonal Staircase | 50x50 | Iterative BFS (Queue) | OK | 0.06 | 0.05 | 0.00 | 20.7 | 99 | 99 | 1 |
| Diagonal Staircase | 50x50 | Scanline (Optimized) | OK | 0.06 | 0.06 | 0.00 | 20.0 | 99 | 50 | 1 |
| Diagonal Staircase | 100x100 | Recursive DFS (Baseline) | OK | 0.34 | 0.34 | 0.01 | 93.5 | 199 | 797 | 200 |
| Diagonal Staircase | 100x100 | Iterative DFS (Stack) | OK | 0.18 | 0.17 | 0.01 | 82.0 | 199 | 199 | 1 |
| Diagonal Staircase | 100x100 | Iterative BFS (Queue) | OK | 0.12 | 0.12 | 0.00 | 81.0 | 199 | 199 | 1 |
| Diagonal Staircase | 100x100 | Scanline (Optimized) | OK | 0.13 | 0.14 | 0.00 | 80.2 | 199 | 100 | 1 |
| Diagonal Staircase | 200x200 | Recursive DFS (Baseline) | OK | 1.18 | 1.12 | 0.16 | 343.8 | 399 | 1,597 | 400 |
| Diagonal Staircase | 200x200 | Iterative DFS (Stack) | OK | 0.38 | 0.38 | 0.01 | 322.6 | 399 | 399 | 1 |
| Diagonal Staircase | 200x200 | Iterative BFS (Queue) | OK | 0.26 | 0.26 | 0.00 | 321.6 | 399 | 399 | 1 |
| Diagonal Staircase | 200x200 | Scanline (Optimized) | OK | 0.31 | 0.31 | 0.01 | 320.8 | 399 | 200 | 1 |
| Diagonal Staircase | 400x400 | Recursive DFS (Baseline) | OK | 17.10 | 17.14 | 0.41 | 1342.9 | 799 | 3,197 | 800 |
| Diagonal Staircase | 400x400 | Iterative DFS (Stack) | OK | 0.84 | 0.84 | 0.01 | 1271.7 | 799 | 799 | 1 |
| Diagonal Staircase | 400x400 | Iterative BFS (Queue) | OK | 0.67 | 0.63 | 0.12 | 1271.6 | 799 | 799 | 1 |
| Diagonal Staircase | 400x400 | Scanline (Optimized) | OK | 0.71 | 0.71 | 0.03 | 1270.8 | 799 | 400 | 1 |
