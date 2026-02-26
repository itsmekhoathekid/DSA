"""
Queue — Theory & Practice
==========================

THEORY
------
A queue is a linear data structure that follows the
**FIFO** (First-In, First-Out) principle.

Imagine a line at a checkout: the first person to join is the first served.

Core operations:
  enqueue(item) — add an item to the back    O(1)
  dequeue()     — remove item from the front O(1)
  peek()        — view front item            O(1)
  is_empty()    — check whether empty        O(1)

Implementations:
  1. collections.deque  — O(1) appends and pops from both ends
  2. Linked list        — classic manual implementation
  3. Circular array     — fixed-size, avoids shifting

Common use-cases:
  • CPU / IO scheduling
  • Print spoolers
  • Breadth-First Search (BFS)
  • Producer-consumer pipelines

Variants:
  • Deque (double-ended queue) — push/pop at both ends
  • Priority Queue             — dequeue by priority (see heap)
"""

from collections import deque


# ──────────────────────────────────────────────
# Queue using collections.deque
# ──────────────────────────────────────────────

class Queue:
    """
    FIFO Queue backed by collections.deque.

    deque gives O(1) appendright (enqueue) and popleft (dequeue).
    """

    def __init__(self):
        self._data = deque()

    def enqueue(self, item):
        """Add *item* to the back of the queue."""
        self._data.append(item)

    def dequeue(self):
        """Remove and return the front item. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("dequeue from an empty queue")
        return self._data.popleft()

    def peek(self):
        """Return the front item without removing it. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("peek at an empty queue")
        return self._data[0]

    def is_empty(self):
        return len(self._data) == 0

    def __len__(self):
        return len(self._data)

    def __repr__(self):
        return "front → " + " → ".join(str(v) for v in self._data) + " ← back"


# ──────────────────────────────────────────────
# Deque (Double-Ended Queue)
# ──────────────────────────────────────────────

class Deque:
    """
    Double-Ended Queue — supports O(1) push/pop at both front and back.

    Useful for sliding-window problems and palindrome checking.
    """

    def __init__(self):
        self._data = deque()

    def push_front(self, item):
        self._data.appendleft(item)

    def push_back(self, item):
        self._data.append(item)

    def pop_front(self):
        if not self._data:
            raise IndexError("pop from empty deque")
        return self._data.popleft()

    def pop_back(self):
        if not self._data:
            raise IndexError("pop from empty deque")
        return self._data.pop()

    def is_empty(self):
        return len(self._data) == 0

    def __repr__(self):
        return "Deque([" + ", ".join(str(v) for v in self._data) + "])"


# ──────────────────────────────────────────────
# Demo
# ──────────────────────────────────────────────

if __name__ == "__main__":
    print("=== Queue ===")
    q = Queue()
    for v in ["A", "B", "C"]:
        q.enqueue(v)
    print("After enqueue A, B, C:", q)
    print("Peek:", q.peek())
    print("Dequeue:", q.dequeue())
    print("After dequeue:", q)

    print("\n=== Deque ===")
    dq = Deque()
    dq.push_back(1)
    dq.push_back(2)
    dq.push_front(0)
    print("After push_back(1,2) and push_front(0):", dq)
    print("pop_front:", dq.pop_front())
    print("pop_back:", dq.pop_back())
    print("After pops:", dq)
