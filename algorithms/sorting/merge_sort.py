"""
Merge Sort — Theory & Practice
================================

THEORY
------
Merge Sort is a **divide-and-conquer** sorting algorithm.

Steps
-----
  1. Divide  — split the array in half recursively until size 1
  2. Conquer — single-element arrays are already sorted
  3. Combine — merge two sorted halves into one sorted array

The key insight: merging two already-sorted arrays takes O(n).

Visualisation (array [5, 2, 4, 1, 3])
--------------------------------------
  Split:   [5, 2] [4, 1, 3]
  Split:   [5][2] [4][1, 3]
  Split:              [1][3]
  Merge:   [2, 5] [4] [1, 3]
  Merge:   [2, 5] [1, 3, 4]
  Merge:   [1, 2, 3, 4, 5]

Time complexity
---------------
  Best / Average / Worst : O(n log n)  — always divides in half

Space complexity: O(n)  — auxiliary array for merging
Stable: Yes
Not in-place (standard implementation).

When to use:
  • Guaranteed O(n log n) regardless of input
  • Sorting linked lists (no random access needed)
  • External sorting (data too large for memory)
"""


def merge_sort(arr: list) -> list:
    """
    Return a new sorted list using Merge Sort.
    The original *arr* is not modified.
    """
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return _merge(left, right)


def _merge(left: list, right: list) -> list:
    """Merge two sorted lists into one sorted list."""
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# ──────────────────────────────────────────────
# Demo
# ──────────────────────────────────────────────

if __name__ == "__main__":
    tests = [
        [5, 2, 4, 6, 1, 3],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [],
        [42],
    ]
    for arr in tests:
        print(f"  {arr} → {merge_sort(arr)}")
