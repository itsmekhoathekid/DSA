"""
Binary Search Tree (BST) — Theory & Practice
============================================

THEORY
------
A Binary Search Tree is a rooted binary tree where every node satisfies:
  left subtree values  <  node value  <  right subtree values

This ordering property lets us perform search/insert/delete in
O(log n) on average (height of a balanced tree).

Worst case O(n) occurs when the tree degenerates into a linked list
(e.g. inserting sorted data).  Self-balancing trees (AVL, Red-Black)
solve this by maintaining O(log n) height.

Key operations
--------------
  insert(val)   O(log n) avg  O(n) worst
  search(val)   O(log n) avg  O(n) worst
  delete(val)   O(log n) avg  O(n) worst
  min / max     O(log n) avg
  in-order traversal → sorted sequence  O(n)

Traversals
----------
  In-order   (left, root, right) → ascending order
  Pre-order  (root, left, right) → useful for copying/serialising
  Post-order (left, right, root) → useful for deletion / expression trees
  Level-order (BFS)             → level-by-level
"""

from collections import deque


class BSTNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


class BinarySearchTree:

    def __init__(self):
        self.root = None

    # ── Insert ──────────────────────────────────

    def insert(self, val):
        """Insert *val* into the BST."""
        self.root = self._insert(self.root, val)

    def _insert(self, node, val):
        if node is None:
            return BSTNode(val)
        if val < node.val:
            node.left = self._insert(node.left, val)
        elif val > node.val:
            node.right = self._insert(node.right, val)
        # duplicate values are ignored
        return node

    # ── Search ──────────────────────────────────

    def search(self, val) -> bool:
        """Return True if *val* exists in the BST."""
        return self._search(self.root, val)

    def _search(self, node, val):
        if node is None:
            return False
        if val == node.val:
            return True
        if val < node.val:
            return self._search(node.left, val)
        return self._search(node.right, val)

    # ── Delete ──────────────────────────────────

    def delete(self, val):
        """Remove *val* from the BST (no-op if absent)."""
        self.root = self._delete(self.root, val)

    def _delete(self, node, val):
        if node is None:
            return None
        if val < node.val:
            node.left = self._delete(node.left, val)
        elif val > node.val:
            node.right = self._delete(node.right, val)
        else:
            # Case 1: no left child
            if node.left is None:
                return node.right
            # Case 2: no right child
            if node.right is None:
                return node.left
            # Case 3: two children — replace with in-order successor
            successor = self._min_node(node.right)
            node.val = successor.val
            node.right = self._delete(node.right, successor.val)
        return node

    # ── Min / Max ────────────────────────────────

    def minimum(self):
        if self.root is None:
            return None
        return self._min_node(self.root).val

    def _min_node(self, node):
        while node.left:
            node = node.left
        return node

    def maximum(self):
        if self.root is None:
            return None
        node = self.root
        while node.right:
            node = node.right
        return node.val

    # ── Traversals ───────────────────────────────

    def inorder(self):
        """Return values in sorted ascending order."""
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.val)
            self._inorder(node.right, result)

    def preorder(self):
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, node, result):
        if node:
            result.append(node.val)
            self._preorder(node.left, result)
            self._preorder(node.right, result)

    def postorder(self):
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, node, result):
        if node:
            self._postorder(node.left, result)
            self._postorder(node.right, result)
            result.append(node.val)

    def level_order(self):
        """BFS level-by-level traversal."""
        if self.root is None:
            return []
        result, queue = [], deque([self.root])
        while queue:
            node = queue.popleft()
            result.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return result

    def height(self):
        """Return the height of the tree (0 for a single node)."""
        return self._height(self.root)

    def _height(self, node):
        if node is None:
            return -1
        return 1 + max(self._height(node.left), self._height(node.right))


# ──────────────────────────────────────────────
# Demo
# ──────────────────────────────────────────────

if __name__ == "__main__":
    bst = BinarySearchTree()
    values = [5, 3, 7, 1, 4, 6, 8]
    for v in values:
        bst.insert(v)

    print("Inserted:", values)
    print("In-order  (sorted):", bst.inorder())
    print("Pre-order          :", bst.preorder())
    print("Post-order         :", bst.postorder())
    print("Level-order (BFS)  :", bst.level_order())
    print("Min:", bst.minimum(), " Max:", bst.maximum())
    print("Height:", bst.height())

    print("\nSearch 4:", bst.search(4))
    print("Search 9:", bst.search(9))

    bst.delete(3)
    print("\nAfter deleting 3, in-order:", bst.inorder())
