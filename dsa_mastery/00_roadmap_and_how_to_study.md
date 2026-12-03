# DSA-1 & DSA-2 Complete Mastery Roadmap (Zero to Viva-Ready)

> **Goal:** Take you from **0 knowledge of DSA** to confidently explaining concepts, writing clean beginner Python code, recognizing problem-solving patterns, and acing your viva across the **entire DSA-1 and DSA-2 syllabi**.

---

## How the 8 Study Guides Map to Your Official Syllabi

| File | Covers Syllabus Modules | Key Topics & Algorithms |
|---|---|---|
| [`01_complexity_and_recursion_basics.md`](01_complexity_and_recursion_basics.md) | **DSA-1 Module 1** | Algorithm basics, Time vs Space, Big-O / Theta / Omega, loop & recursion analysis, complexity classes (`O(1)` to `O(2^n)`), recursion fundamentals |
| [`02_searching_sorting_and_file_org.md`](02_searching_sorting_and_file_org.md) | **DSA-1 Modules 2 & 6** | Linear & Binary Search; Bubble, Selection, Insertion, Merge, Quick Sort; Sequential / ISAM / Direct File Org; Greedy & Dynamic Programming basics |
| [`03_array_optimization_techniques.md`](03_array_optimization_techniques.md) | **DSA-2 Module 1** | Two-Pointer, Sliding Window (Fixed & Variable), Prefix Sum, Difference Arrays, Suffix Sum, Kadane's Algorithm |
| [`04_linked_lists_complete.md`](04_linked_lists_complete.md) | **DSA-1 Mod 3 & DSA-2 Mod 2** | Singly, Doubly, Circular Linked Lists; Merge Sorted Lists, Reverse, Reverse in K-Groups, Floyd's Cycle Detection & Removal, Middle Node, Nth from End, Rotate, Remove Duplicates |
| [`05_stacks_and_queues.md`](05_stacks_and_queues.md) | **DSA-1 Modules 3 & 4** | Stack (LIFO), Infix/Postfix/Prefix expression evaluation & conversion, Queue (FIFO), Circular Queue, Deque, direct link to Flood Fill |
| [`06_trees_bst_avl_and_heaps.md`](06_trees_bst_avl_and_heaps.md) | **DSA-1 Mod 4 & DSA-2 Mod 3** | Binary Trees & Traversals, BST (Insert/Delete/Search), AVL Trees & 4 Rotations, Red-Black & B/B+ Trees intro, Min/Max Heap, Heapify, Heap Sort, Priority Queue |
| [`07_hashing_and_graph_representations.md`](07_hashing_and_graph_representations.md) | **DSA-1 Mod 5 & DSA-2 Mod 4** | Hash Functions, Collisions (Chaining, Linear & Quadratic Probing), Directed/Undirected/Weighted Graphs, Adjacency Matrix vs Adjacency List, File Input |
| [`08_graph_algorithms_bfs_dfs_sp_mst.md`](08_graph_algorithms_bfs_dfs_sp_mst.md) | **DSA-1 Mod 5 & DSA-2 Mod 5** | BFS, DFS, Connected Components, Dijkstra, Bellman-Ford (Negative Cycle Detection), Prim's MST, Kruskal's MST (Disjoint Set / Union-Find) |

---

## How to Study Efficiently (Even Starting from Zero)

1. **Read in order `01 -> 08`:** Each file builds on the previous one.
2. **Don't memorize code blindly — memorize the "Why & Pattern":**
   - In a viva, examiners rarely ask you to recite 50 lines perfectly; they ask *"Why did you use X instead of Y?"*, *"What is the time complexity?"*, and *"Draw/trace a small example."*
3. **Use the Pattern Recognition Cheat-Sheet:**
   - **Sorted array or search space?** -> Binary Search or Two-Pointer.
   - **Contiguous subarray / substring?** -> Sliding Window, Prefix Sum, or Kadane's.
   - **Linked list cycle / middle / Nth from end?** -> Fast & Slow Pointers.
   - **Undo / nested brackets / DFS?** -> Stack (LIFO).
   - **Shortest unweighted path / level-by-level / BFS?** -> Queue (FIFO).
   - **Top-K / min or max repeatedly?** -> Heap / Priority Queue.
   - **Fast `O(1)` lookup by key?** -> Hash Table (`dict` / `set`).
   - **2D Grid / Network / Connections?** -> Graph (BFS / DFS / Dijkstra / MST).
4. **Practice tracing with 4-5 elements on paper:** Every guide includes a hand-worked dry run so you can practice explaining it out loud.
