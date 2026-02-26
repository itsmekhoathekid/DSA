# DSA — Data Structures & Algorithms

A self-study reference for relearning DSA with **theory** explanations and **practice** implementations in Python.

---

## Table of Contents

### Data Structures
| Topic | File |
|-------|------|
| Linked List (Singly & Doubly) | [data_structures/linked_list/linked_list.py](data_structures/linked_list/linked_list.py) |
| Stack | [data_structures/stack/stack.py](data_structures/stack/stack.py) |
| Queue | [data_structures/queue/queue.py](data_structures/queue/queue.py) |
| Binary Search Tree | [data_structures/tree/binary_search_tree.py](data_structures/tree/binary_search_tree.py) |
| Min Heap | [data_structures/heap/min_heap.py](data_structures/heap/min_heap.py) |
| Hash Table | [data_structures/hash_table/hash_table.py](data_structures/hash_table/hash_table.py) |

### Algorithms
| Topic | File |
|-------|------|
| Bubble Sort | [algorithms/sorting/bubble_sort.py](algorithms/sorting/bubble_sort.py) |
| Merge Sort | [algorithms/sorting/merge_sort.py](algorithms/sorting/merge_sort.py) |
| Quick Sort | [algorithms/sorting/quick_sort.py](algorithms/sorting/quick_sort.py) |
| Linear Search | [algorithms/searching/linear_search.py](algorithms/searching/linear_search.py) |
| Binary Search | [algorithms/searching/binary_search.py](algorithms/searching/binary_search.py) |
| BFS / DFS (Graph) | [algorithms/graph/bfs_dfs.py](algorithms/graph/bfs_dfs.py) |

---

## Complexity Cheat Sheet

### Data Structures
| Structure | Access | Search | Insert | Delete |
|-----------|--------|--------|--------|--------|
| Array | O(1) | O(n) | O(n) | O(n) |
| Linked List | O(n) | O(n) | O(1) | O(1) |
| Stack | O(n) | O(n) | O(1) | O(1) |
| Queue | O(n) | O(n) | O(1) | O(1) |
| BST (avg) | O(log n) | O(log n) | O(log n) | O(log n) |
| Hash Table | N/A | O(1) avg | O(1) avg | O(1) avg |
| Min Heap | O(1) min | O(n) | O(log n) | O(log n) |

### Sorting Algorithms
| Algorithm | Best | Average | Worst | Space |
|-----------|------|---------|-------|-------|
| Bubble Sort | O(n) | O(n²) | O(n²) | O(1) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) |

---

## How to Run

Each file is self-contained and includes a `__main__` block with examples.

```bash
python data_structures/linked_list/linked_list.py
python algorithms/sorting/merge_sort.py
# etc.
```
