"""
Linked List — Theory & Practice
================================

THEORY
------
A linked list is a linear data structure where elements (nodes) are stored
in non-contiguous memory locations. Each node holds:
  - data  : the value stored
  - next  : a reference (pointer) to the next node

Compared to arrays:
  + O(1) insertion/deletion at head (no shifting required)
  - O(n) random access (must traverse from head)
  - Extra memory for the pointer in each node

Types:
  • Singly Linked List  — each node points only forward
  • Doubly Linked List  — each node points forward AND backward

Common use-cases: implementing stacks/queues, undo history, LRU caches.
"""


# ──────────────────────────────────────────────
# Singly Linked List
# ──────────────────────────────────────────────

class SNode:
    """Node for a singly linked list."""
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    """
    Singly Linked List

    Time complexities
    -----------------
    prepend   : O(1)
    append    : O(n)  — O(1) with a tail pointer
    delete    : O(n)  — need to find previous node
    search    : O(n)
    """

    def __init__(self):
        self.head = None

    def prepend(self, data):
        """Insert a new node at the beginning."""
        node = SNode(data)
        node.next = self.head
        self.head = node

    def append(self, data):
        """Insert a new node at the end."""
        node = SNode(data)
        if self.head is None:
            self.head = node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = node

    def delete(self, data):
        """Remove the first node whose data matches *data*."""
        if self.head is None:
            return
        if self.head.data == data:
            self.head = self.head.next
            return
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                return
            current = current.next

    def search(self, data):
        """Return the node containing *data*, or None if not found."""
        current = self.head
        while current:
            if current.data == data:
                return current
            current = current.next
        return None

    def to_list(self):
        """Return all node values as a Python list."""
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def __repr__(self):
        return " -> ".join(str(v) for v in self.to_list()) + " -> None"


# ──────────────────────────────────────────────
# Doubly Linked List
# ──────────────────────────────────────────────

class DNode:
    """Node for a doubly linked list."""
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    """
    Doubly Linked List

    The extra *prev* pointer enables:
      • O(1) deletion given a node reference (no need to find previous)
      • Bidirectional traversal

    Time complexities
    -----------------
    prepend / append : O(1)  — maintained tail pointer
    delete_node      : O(1)  — given direct node reference
    search           : O(n)
    """

    def __init__(self):
        self.head = None
        self.tail = None

    def prepend(self, data):
        node = DNode(data)
        if self.head is None:
            self.head = self.tail = node
        else:
            node.next = self.head
            self.head.prev = node
            self.head = node

    def append(self, data):
        node = DNode(data)
        if self.tail is None:
            self.head = self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node

    def delete_node(self, node):
        """Remove a node given a direct reference — O(1)."""
        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev

    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def __repr__(self):
        return "None <-> " + " <-> ".join(str(v) for v in self.to_list()) + " <-> None"


# ──────────────────────────────────────────────
# Demo
# ──────────────────────────────────────────────

if __name__ == "__main__":
    print("=== Singly Linked List ===")
    sll = SinglyLinkedList()
    for v in [1, 2, 3, 4, 5]:
        sll.append(v)
    print("After appending 1-5:", sll)

    sll.prepend(0)
    print("After prepending 0:", sll)

    sll.delete(3)
    print("After deleting 3:", sll)

    node = sll.search(4)
    print("Search for 4:", node.data if node else "Not found")

    print("\n=== Doubly Linked List ===")
    dll = DoublyLinkedList()
    for v in [10, 20, 30]:
        dll.append(v)
    print("After appending 10, 20, 30:", dll)

    dll.prepend(5)
    print("After prepending 5:", dll)

    # delete the tail node directly — O(1)
    dll.delete_node(dll.tail)
    print("After deleting tail (30):", dll)
