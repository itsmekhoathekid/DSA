"""
Bubble Sort — Theory & Practice
=================================

THEORY
------
Bubble Sort repeatedly steps through the list, compares adjacent elements,
and swaps them if they are in the wrong order.  The largest element
"bubbles" to the end after each pass.

Algorithm (ascending order)
---------------------------
  for i in range(n):
      for j in range(0, n-i-1):
          if arr[j] > arr[j+1]:
              swap(arr[j], arr[j+1])

Optimization: track whether any swap occurred in a pass.
If no swaps → array is already sorted → early exit.
This gives O(n) best-case on an already-sorted input.

Time complexity
---------------
  Best    O(n)   — already sorted (with early-exit flag)
  Average O(n²)
  Worst   O(n²)  — reverse-sorted

Space complexity: O(1)  (in-place)
Stable: Yes — equal elements keep their original relative order.

When to use: Educational purposes only; rarely used in production
             due to O(n²) average case.
"""


def bubble_sort(arr: list) -> list:
    """
    Sort *arr* in ascending order using Bubble Sort (in-place).
    Returns the same list for convenience.
    """
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:          # early exit — already sorted
            break
    return arr


# ──────────────────────────────────────────────
# Demo
# ──────────────────────────────────────────────

if __name__ == "__main__":
    tests = [
        [64, 34, 25, 12, 22, 11, 90],
        [1, 2, 3, 4, 5],      # already sorted → O(n)
        [5, 4, 3, 2, 1],      # reverse sorted → worst case
        [],
        [42],
    ]
    for arr in tests:
        original = list(arr)
        result = bubble_sort(arr)
        print(f"  {original} → {result}")
