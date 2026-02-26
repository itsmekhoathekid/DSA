"""
Min Heap — Theory & Practice
==============================

THEORY
------
A heap is a complete binary tree stored as an array that satisfies the
**heap property**:

  Min-Heap: parent ≤ children  →  minimum element is always at the root
  Max-Heap: parent ≥ children  →  maximum element is always at the root

Array representation
--------------------
For a node at index i:
  left child  : 2*i + 1
  right child : 2*i + 2
  parent      : (i - 1) // 2

Key operations
--------------
  push(val)   — insert at end, then "bubble up"    O(log n)
  pop()       — remove root, move last to root, "bubble down"  O(log n)
  peek()      — return root value                  O(1)
  heapify(arr)— build heap from a list in-place    O(n)

Common use-cases:
  • Priority Queues
  • Heap Sort
  • Dijkstra's / Prim's graph algorithms
  • Finding k-th smallest/largest element
"""


class MinHeap:
    """
    Min-Heap backed by a Python list.

    The smallest element is always at index 0.
    """

    def __init__(self):
        self._data = []

    # ── Helpers ────────────────────────────────

    @staticmethod
    def _parent(i):
        return (i - 1) // 2

    @staticmethod
    def _left(i):
        return 2 * i + 1

    @staticmethod
    def _right(i):
        return 2 * i + 2

    def _swap(self, i, j):
        self._data[i], self._data[j] = self._data[j], self._data[i]

    # ── Core operations ────────────────────────

    def push(self, val):
        """Insert *val* and restore the heap property."""
        self._data.append(val)
        self._bubble_up(len(self._data) - 1)

    def _bubble_up(self, i):
        while i > 0:
            p = self._parent(i)
            if self._data[i] < self._data[p]:
                self._swap(i, p)
                i = p
            else:
                break

    def pop(self):
        """Remove and return the minimum element. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("pop from an empty heap")
        # Swap root with last element, remove last, then bubble down
        self._swap(0, len(self._data) - 1)
        minimum = self._data.pop()
        if self._data:
            self._bubble_down(0)
        return minimum

    def _bubble_down(self, i):
        n = len(self._data)
        while True:
            smallest = i
            l, r = self._left(i), self._right(i)
            if l < n and self._data[l] < self._data[smallest]:
                smallest = l
            if r < n and self._data[r] < self._data[smallest]:
                smallest = r
            if smallest == i:
                break
            self._swap(i, smallest)
            i = smallest

    def peek(self):
        """Return the minimum element without removing it."""
        if self.is_empty():
            raise IndexError("peek at an empty heap")
        return self._data[0]

    def is_empty(self):
        return len(self._data) == 0

    def __len__(self):
        return len(self._data)

    def __repr__(self):
        return f"MinHeap({self._data})"

    # ── Build from list ─────────────────────────

    @classmethod
    def heapify(cls, arr):
        """
        Build a MinHeap from an existing list in O(n) time.

        Works by calling _bubble_down on every non-leaf node
        from the bottom up.
        """
        h = cls()
        h._data = list(arr)
        # Last non-leaf index
        start = cls._parent(len(h._data) - 1)
        for i in range(start, -1, -1):
            h._bubble_down(i)
        return h


# ──────────────────────────────────────────────
# Demo
# ──────────────────────────────────────────────

if __name__ == "__main__":
    print("=== Min Heap (push / pop) ===")
    h = MinHeap()
    for v in [5, 3, 8, 1, 4]:
        h.push(v)
        print(f"  push({v}) → {h}")

    print("\nPopping in order (should be ascending):")
    while not h.is_empty():
        print(f"  pop() → {h.pop()}")

    print("\n=== heapify([9, 4, 7, 1, 8, 3]) ===")
    h2 = MinHeap.heapify([9, 4, 7, 1, 8, 3])
    print("Heap array:", h2)
    print("Pop sequence:", [h2.pop() for _ in range(len(h2) + 1) if not h2.is_empty()])
