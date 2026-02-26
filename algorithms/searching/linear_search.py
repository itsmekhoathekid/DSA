"""
Linear Search — Theory & Practice
===================================

THEORY
------
Linear search (sequential search) scans every element from left to right
until the target is found or the list is exhausted.

Algorithm
---------
  for i, element in enumerate(arr):
      if element == target:
          return i
  return -1

Time complexity
---------------
  Best    O(1)  — target is the first element
  Average O(n)
  Worst   O(n)  — target is last or absent

Space complexity: O(1)

No prerequisite: works on any list (sorted or unsorted).

When to use:
  • Small lists where binary search setup overhead isn't worth it
  • Unsorted data
  • Searching once (sorting first would take O(n log n))
"""


def linear_search(arr: list, target) -> int:
    """
    Return the index of *target* in *arr*, or -1 if not found.
    """
    for i, element in enumerate(arr):
        if element == target:
            return i
    return -1


def linear_search_all(arr: list, target) -> list:
    """Return a list of ALL indices where *target* appears."""
    return [i for i, element in enumerate(arr) if element == target]


# ──────────────────────────────────────────────
# Demo
# ──────────────────────────────────────────────

if __name__ == "__main__":
    arr = [4, 2, 7, 1, 9, 3, 7]
    print("Array:", arr)

    target = 7
    idx = linear_search(arr, target)
    print(f"First index of {target}: {idx}")

    all_idx = linear_search_all(arr, target)
    print(f"All indices of {target}: {all_idx}")

    print(f"Search for 99: {linear_search(arr, 99)}")
