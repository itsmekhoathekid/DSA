"""
Quick Sort — Theory & Practice
================================

THEORY
------
Quick Sort is a **divide-and-conquer** algorithm that sorts in-place.

Steps
-----
  1. Choose a pivot element (here: last element)
  2. Partition: rearrange so that
       - all elements < pivot are to the LEFT
       - all elements > pivot are to the RIGHT
       - pivot is in its final sorted position
  3. Recursively sort the left and right sub-arrays

Lomuto partition scheme (used here)
-------------------------------------
  pivot = arr[high]
  i = low - 1                       # boundary of smaller region
  for j = low to high-1:
      if arr[j] <= pivot:
          i++
          swap(arr[i], arr[j])
  swap(arr[i+1], arr[high])         # place pivot
  return i+1

Time complexity
---------------
  Best    O(n log n) — pivot divides evenly
  Average O(n log n)
  Worst   O(n²)      — pivot always min or max (e.g. sorted input)

Worst-case can be mitigated by:
  • Random pivot selection
  • Median-of-three pivot

Space complexity: O(log n) average (call stack depth)
Stable: No (standard Lomuto/Hoare)

When to use:
  • In-place sorting with low overhead
  • Average-case fastest among O(n log n) algorithms in practice
  • Python's built-in sort (Timsort) is usually better, but this
    is essential for understanding algorithm design
"""

import random


def quick_sort(arr: list, low: int = 0, high: int = None) -> list:
    """
    Sort *arr* in-place using Quick Sort.
    Returns *arr* for convenience.
    """
    if high is None:
        high = len(arr) - 1
    if low < high:
        pivot_index = _partition(arr, low, high)
        quick_sort(arr, low, pivot_index - 1)
        quick_sort(arr, pivot_index + 1, high)
    return arr


def _partition(arr: list, low: int, high: int) -> int:
    """Lomuto partition: place pivot in correct position, return its index."""
    # Randomise pivot to avoid worst-case on sorted input
    rand_index = random.randint(low, high)
    arr[rand_index], arr[high] = arr[high], arr[rand_index]

    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


# ──────────────────────────────────────────────
# Demo
# ──────────────────────────────────────────────

if __name__ == "__main__":
    tests = [
        [3, 6, 8, 10, 1, 2, 1],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [],
        [42],
    ]
    for arr in tests:
        original = list(arr)
        result = quick_sort(arr)
        print(f"  {original} → {result}")
