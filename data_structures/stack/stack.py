"""
Stack — Theory & Practice
==========================

THEORY
------
A stack is a linear data structure that follows the
**LIFO** (Last-In, First-Out) principle.

Imagine a stack of plates: you always add/remove from the top.

Core operations:
  push(item)  — add an item to the top          O(1)
  pop()       — remove and return the top item  O(1)
  peek()      — view the top item (no remove)   O(1)
  is_empty()  — check whether the stack is empty O(1)

Implementations:
  1. Using a Python list (dynamic array) — simplest
  2. Using a linked list               — avoids reallocation

Common use-cases:
  • Function call stack / recursion
  • Undo/redo in editors
  • Balanced parentheses checking
  • Expression evaluation (infix → postfix)
  • Depth-First Search (iterative)
"""


# ──────────────────────────────────────────────
# Stack using Python list
# ──────────────────────────────────────────────

class Stack:
    """
    Stack backed by a Python list.

    The *end* of the list is the top of the stack so that
    push/pop both run in amortized O(1).
    """

    def __init__(self):
        self._data = []

    def push(self, item):
        """Push *item* onto the top of the stack."""
        self._data.append(item)

    def pop(self):
        """Remove and return the top item. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("pop from an empty stack")
        return self._data.pop()

    def peek(self):
        """Return the top item without removing it. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("peek at an empty stack")
        return self._data[-1]

    def is_empty(self):
        return len(self._data) == 0

    def __len__(self):
        return len(self._data)

    def __repr__(self):
        return f"Stack({self._data}  ← top)"


# ──────────────────────────────────────────────
# Classic problem: Balanced Parentheses
# ──────────────────────────────────────────────

def is_balanced(expression: str) -> bool:
    """
    Check whether brackets in *expression* are balanced.

    Examples
    --------
    is_balanced("({[]})")  → True
    is_balanced("([)]")    → False
    is_balanced("{")       → False
    """
    matching = {')': '(', ']': '[', '}': '{'}
    stack = Stack()
    for ch in expression:
        if ch in "([{":
            stack.push(ch)
        elif ch in ")]}":
            if stack.is_empty() or stack.pop() != matching[ch]:
                return False
    return stack.is_empty()


# ──────────────────────────────────────────────
# Demo
# ──────────────────────────────────────────────

if __name__ == "__main__":
    print("=== Stack ===")
    s = Stack()
    for v in [1, 2, 3]:
        s.push(v)
    print("After pushing 1, 2, 3:", s)
    print("Peek:", s.peek())
    print("Pop:", s.pop())
    print("After pop:", s)
    print("Size:", len(s))

    print("\n=== Balanced Parentheses ===")
    tests = ["({[]})", "([)]", "{", "(())", ""]
    for expr in tests:
        print(f"  {expr!r:12} → {is_balanced(expr)}")
