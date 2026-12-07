# DSA-1 & DSA-2 Complete Mastery Roadmap (Zero Knowledge to Pro)

> **Welcome!** This folder contains **8 deep, self-contained textbooks** written specifically for someone starting with **zero DSA background**. Every guide starts from plain-English intuition and everyday analogies, builds up to step-by-step paper dry runs, teaches you **how to recognize patterns** when solving unseen exam/LeetCode problems, walks through clean beginner Python code line-by-line, proves Time & Space complexity, and closes with viva Q&As.

---

## Step 0: The Two Mental Pictures You Need Before Anything Else

### Mental Picture 1: What Are Data Structures & Algorithms?
Imagine you own **10,000 books**:
- If you dump them in a giant pile on the floor and search for *Harry Potter*, you might check all 10,000 books (**bad Data Structure -> slow Algorithm**).
- If you arrange them alphabetically on numbered shelves (**a sorted Array**), you can open the middle shelf and jump halves—finding ANY book in ~14 checks (**Binary Search**).
- If you put a magical catalog card linking each book title directly to its exact shelf number (**a Hash Table**), you walk straight to the book in **1 step (`O(1)`)**!

**Data Structure** = *how you organize data in computer memory (RAM).*  
**Algorithm** = *the step-by-step recipe you run on that data structure.*  
Choose the right Data Structure, and the Algorithm becomes 100× faster and simpler!

### Mental Picture 2: How Computer Memory (RAM) Works
Think of RAM as a giant street of numbered lockers (`Address 0, 1, 2, 3, ...`):
- **Contiguous Memory (Arrays / Python `list`):** Lockers sit side-by-side (`100, 101, 102, 103`). Because they sit next to each other, jumping straight to `arr[500]` is instant math (`base + 500`), **O(1)**! Downside: squeezing a new locker into the middle forces everyone after it to shift!
- **Linked Memory (Linked Lists, Trees, Graphs):** Lockers can be anywhere in the city! Each locker holds data PLUS the **address (pointer/reference)** of the next locker. Inserting a new locker just updates two address labels (`O(1)`), **but** finding the 500th locker requires following 500 arrows one by one (`O(n)`).

---

## Complete Syllabus-to-Guide Map

| Guide | Official Syllabus Modules Covered | Every Topic Inside |
|---|---|---|
| [`01_complexity_and_recursion_basics.md`](01_complexity_and_recursion_basics.md) | **DSA-1 Module 1** | Algorithm basics & 5 properties; Time/Space; Best/Avg/Worst; `O`, `Omega`, `Theta`; loop & recursion complexity rules; `O(1)` to `O(2^n)`; Time–Space trade-offs; Recursion from zero (call stack, frames, factorial, fast power, recursion tree) |
| [`02_searching_sorting_and_file_org.md`](02_searching_sorting_and_file_org.md) | **DSA-1 Modules 2 & 6** | Linear Search, Binary Search (+ boundary variants); Bubble, Selection, Insertion, Merge, Quick Sort (dry runs, stability, tradeoffs); File Org (Sequential, ISAM, Direct Hashing); Greedy vs Dynamic Programming (Activity Selection, Knapsack, Coin Change, Fibonacci DP) |
| [`03_array_optimization_techniques.md`](03_array_optimization_techniques.md) | **DSA-2 Module 1** | Array basics; Two-Pointer (Two Sum, Remove Duplicates, Container With Most Water); Sliding Window (Fixed Max Sum, Variable Longest Substring Without Repeating Characters); Prefix Sum, Difference Array & Suffix Sum; Kadane's Algorithm + Circular variation |
| [`04_linked_lists_complete.md`](04_linked_lists_complete.md) | **DSA-1 Mod 3 & DSA-2 Mod 2** | Singly, Doubly, Circular Linked Lists; CRUD operations; Merge Two Sorted Lists; Reverse List; Reverse Every K Nodes / Groups; Floyd's Cycle Detection & Loop Removal; Find Middle; Delete Nth From End; Rotate List; Remove Duplicates |
| [`05_stacks_and_queues.md`](05_stacks_and_queues.md) | **DSA-1 Modules 3 & 4** | Stack (LIFO), Valid Parentheses, Infix/Postfix/Prefix Conversion & Evaluation; Queue (FIFO), Circular Queue, Deque, Sliding Window Max / BFS; direct connection to Case Study 124 (Flood Fill) |
| [`06_trees_bst_avl_and_heaps.md`](06_trees_bst_avl_and_heaps.md) | **DSA-1 Mod 4 & DSA-2 Mod 3** | Tree terminology; Binary Tree Traversals (Pre/In/Post/Level-order); BST (Search, Insert, Delete all 3 cases); AVL Trees (Balance Factor & LL/RR/LR/RL rotations); Red-Black Trees & B/B+ Trees; Min/Max Heap, Heapify `O(n)` proof, Heap Sort, Priority Queue Simulation, AVL vs BST |
| [`07_hashing_and_graph_representations.md`](07_hashing_and_graph_representations.md) | **DSA-1 Mod 5 & DSA-2 Mod 4** | Hash Functions, Load Factor & Rehashing; Collisions (Chaining, Linear Probing, Quadratic Probing, Tombstones); Graph definitions (Directed, Undirected, Weighted); Adjacency Matrix vs Adjacency List; Reading graphs from files |
| [`08_graph_algorithms_bfs_dfs_sp_mst.md`](08_graph_algorithms_bfs_dfs_sp_mst.md) | **DSA-1 Mod 5 & DSA-2 Mod 5** | BFS, DFS (recursive & iterative), Connected Components; Dijkstra's Shortest Path; Bellman-Ford & Negative Cycle Detection; Kruskal's MST (Union-Find with Path Compression & Rank); Prim's MST; Full Comparisons |

---

## The Problem-Solving "Trigger Word" Playbook

When an exam or coding question hits you, scan for these **exact clues** to know which tool to pull out:

| Clue in the Question | First Algorithm / Data Structure to Try | Guide |
|---|---|---|
| *"Sorted array"* + *"find X / boundary / min capacity"* | **Binary Search** (`O(log n)`) | [02](02_searching_sorting_and_file_org.md) |
| *"Sorted array"* + *"pair sum / remove duplicates / two ends"* | **Two-Pointer** (`O(n)`, `O(1)` space) | [03](03_array_optimization_techniques.md) |
| *"Contiguous subarray / substring"* of size `k` or *"longest without repeats"* | **Sliding Window** (`O(n)`) | [03](03_array_optimization_techniques.md) |
| *"Multiple sum(L..R) queries"* or *"subarray sum equals K"* | **Prefix Sum** (+ Hash Map) | [03](03_array_optimization_techniques.md) |
| *"Maximum sum contiguous subarray"* | **Kadane's Algorithm** (`O(n)`, `O(1)`) | [03](03_array_optimization_techniques.md) |
| *"Linked list middle / cycle / Nth from end"* | **Fast & Slow Pointers** | [04](04_linked_lists_complete.md) |
| *"Matching brackets / undo / nested / postfix / backtrack"* | **Stack** | [05](05_stacks_and_queues.md) |
| *"Minimum steps in unweighted graph/grid / level order"* | **Queue + BFS** | [05](05_stacks_and_queues.md), [08](08_graph_algorithms_bfs_dfs_sp_mst.md) |
| *"Repeatedly need min/max / Kth largest / scheduling"* | **Heap / Priority Queue** | [06](06_trees_bst_avl_and_heaps.md) |
| *"Count frequencies / `O(1)` lookup / detect duplicates"* | **Hash Table (`dict` / `set`)** | [07](07_hashing_and_graph_representations.md) |
| *"Shortest path with `weights >= 0`"* | **Dijkstra's Algorithm** | [08](08_graph_algorithms_bfs_dfs_sp_mst.md) |
| *"Shortest path with negative weights / negative cycle"* | **Bellman-Ford** | [08](08_graph_algorithms_bfs_dfs_sp_mst.md) |
| *"Connect all cities/nodes at minimum total wire cost"* | **Kruskal's or Prim's MST** | [08](08_graph_algorithms_bfs_dfs_sp_mst.md) |
| *"Overlapping subproblems / min cost / count ways"* | **Dynamic Programming** | [02](02_searching_sorting_and_file_org.md) |

---

## 5-Day Viva & Exam Study Routine
- **Day 1:** Read [`docs/04_code_explained_line_by_line.md`](../docs/04_code_explained_line_by_line.md) + Guides **01 & 02**. Trace Binary Search, Merge Sort, and Quick Sort on 6 numbers by hand.
- **Day 2:** Guides **03 & 04** (Two-Pointer, Sliding Window, Prefix Sum, Kadane's, and all Linked List pointer manipulations). Draw the arrows on paper!
- **Day 3:** Guides **05 & 06** (Stacks, Queues, Tree traversals, BST delete 3 cases, AVL rotations, Heaps).
- **Day 4:** Guides **07 & 08** (Hashing collisions, Adjacency List vs Matrix, BFS/DFS, Dijkstra, Bellman-Ford, Kruskal, Prim).
- **Day 5:** Review [`docs/05_project_viva_qa.md`](../docs/05_project_viva_qa.md) and answer every Viva Quick-Fire question out loud without peeking!
