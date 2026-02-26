"""
Binary Search — Theory & Practice
===================================

THEORY
------
Binary Search leverages a **sorted** array to find a target in O(log n)
by repeatedly halving the search space.

Algorithm (iterative)
---------------------
  low, high = 0, len(arr) - 1
  while low <= high:
      mid = (low + high) // 2
      if arr[mid] == target:
          return mid
      elif arr[mid] < target:
          low = mid + 1      # target is in right half
      else:
          high = mid - 1     # target is in left half
  return -1

Why O(log n)?
  Each iteration halves the search space.
  Starting from n elements: n → n/2 → n/4 → … → 1
  Number of steps: log₂(n)

Time complexity
---------------
  Best    O(1)      — target is the middle element
  Average O(log n)
  Worst   O(log n)

Space complexity
----------------
  Iterative : O(1)
  Recursive : O(log n) — call stack depth

Prerequisite: array MUST be sorted.

When to use:
  • Sorted data with random access (array, not linked list)
  • Repeated searches on the same dataset
  • Finding insertion point, lower/upper bounds
"""


def binary_search(arr: list, target) -> int:
    """
    Iterative binary search.
    Return the index of *target* in sorted *arr*, or -1 if not found.
    """
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def binary_search_recursive(arr: list, target, low: int = 0, high: int = None) -> int:
    """
    Recursive binary search.
    Return the index of *target* in sorted *arr*, or -1 if not found.
    """
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, high)
    else:
        return binary_search_recursive(arr, target, low, mid - 1)


def lower_bound(arr: list, target) -> int:
    """
    Return the index of the first element >= *target* (insertion point).
    Equivalent to bisect_left.
    """
    low, high = 0, len(arr)
    while low < high:
        mid = (low + high) // 2
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low


def upper_bound(arr: list, target) -> int:
    """
    Return the index of the first element > *target*.
    Equivalent to bisect_right.
    """
    low, high = 0, len(arr)
    while low < high:
        mid = (low + high) // 2
        if arr[mid] <= target:
            low = mid + 1
        else:
            high = mid
    return low


# ──────────────────────────────────────────────
# Demo
# ──────────────────────────────────────────────

if __name__ == "__main__":
    arr = [1, 3, 5, 7, 9, 11, 13, 15]
    print("Sorted array:", arr)

    for target in [7, 1, 15, 6, 0]:
        idx_iter = binary_search(arr, target)
        idx_rec = binary_search_recursive(arr, target)
        print(f"  search({target:2d}): iterative={idx_iter:2d}  recursive={idx_rec:2d}")

    print("\nBounds for target=7:")
    print(f"  lower_bound: {lower_bound(arr, 7)}  (first index >= 7)")
    print(f"  upper_bound: {upper_bound(arr, 7)}  (first index >  7)")

    arr_dup = [1, 3, 3, 3, 5, 7]
    print(f"\nArray with duplicates: {arr_dup}")
    print(f"  lower_bound(3): {lower_bound(arr_dup, 3)}")
    print(f"  upper_bound(3): {upper_bound(arr_dup, 3)}")
