"""
Graph BFS & DFS — Theory & Practice
======================================

THEORY
------
A graph G = (V, E) is a set of vertices V connected by edges E.

Types:
  • Directed vs Undirected
  • Weighted vs Unweighted
  • Cyclic vs Acyclic (DAG)

Representation
--------------
  Adjacency List  — dict mapping each vertex to its neighbours
    Space: O(V + E)   Good for sparse graphs
  Adjacency Matrix — 2-D array adj[i][j] = 1 if edge exists
    Space: O(V²)      Good for dense graphs

Traversals
----------

BFS — Breadth-First Search
  Uses a Queue (FIFO).
  Explores all neighbours at the current depth before going deeper.
  Guarantees shortest path in an unweighted graph.
  Time: O(V + E)   Space: O(V)

  Algorithm:
    queue = [start], visited = {start}
    while queue:
        node = queue.dequeue()
        process(node)
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.enqueue(neighbour)

DFS — Depth-First Search
  Uses a Stack (LIFO) — or recursion (implicit call stack).
  Explores as far as possible along a branch before backtracking.
  Time: O(V + E)   Space: O(V)

  Algorithm (iterative):
    stack = [start], visited = {start}
    while stack:
        node = stack.pop()
        process(node)
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                stack.push(neighbour)

Applications
------------
  BFS: shortest path (unweighted), level-order traversal, web crawlers
  DFS: cycle detection, topological sort, connected components, maze solving
"""

from collections import deque


# ──────────────────────────────────────────────
# Graph (Adjacency List)
# ──────────────────────────────────────────────

class Graph:
    """Undirected unweighted graph represented as an adjacency list."""

    def __init__(self):
        self._adj = {}   # vertex → list of neighbours

    def add_vertex(self, v):
        if v not in self._adj:
            self._adj[v] = []

    def add_edge(self, u, v):
        """Add an undirected edge between *u* and *v*."""
        self.add_vertex(u)
        self.add_vertex(v)
        self._adj[u].append(v)
        self._adj[v].append(u)

    def neighbours(self, v):
        return self._adj.get(v, [])

    def vertices(self):
        return list(self._adj.keys())

    # ── BFS ─────────────────────────────────────

    def bfs(self, start) -> list:
        """
        Breadth-First Search from *start*.
        Returns vertices in the order they were first visited.
        """
        if start not in self._adj:
            return []
        visited = {start}
        queue = deque([start])
        order = []
        while queue:
            node = queue.popleft()
            order.append(node)
            for neighbour in self._adj[node]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)
        return order

    def bfs_shortest_path(self, start, end) -> list:
        """
        Return the shortest path from *start* to *end* (unweighted).
        Returns an empty list if no path exists.
        """
        if start not in self._adj or end not in self._adj:
            return []
        visited = {start}
        queue = deque([[start]])       # queue of paths
        while queue:
            path = queue.popleft()
            node = path[-1]
            if node == end:
                return path
            for neighbour in self._adj[node]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(path + [neighbour])
        return []

    # ── DFS ─────────────────────────────────────

    def dfs(self, start) -> list:
        """
        Iterative Depth-First Search from *start*.
        Returns vertices in the order they were first visited.
        """
        if start not in self._adj:
            return []
        visited = set()
        stack = [start]
        order = []
        while stack:
            node = stack.pop()
            if node not in visited:
                visited.add(node)
                order.append(node)
                # push neighbours in reverse to preserve natural order
                for neighbour in reversed(self._adj[node]):
                    if neighbour not in visited:
                        stack.append(neighbour)
        return order

    def dfs_recursive(self, start) -> list:
        """Recursive DFS — returns vertices in visit order."""
        visited = set()
        order = []
        self._dfs_rec(start, visited, order)
        return order

    def _dfs_rec(self, node, visited, order):
        visited.add(node)
        order.append(node)
        for neighbour in self._adj.get(node, []):
            if neighbour not in visited:
                self._dfs_rec(neighbour, visited, order)

    # ── Connected components ─────────────────────

    def connected_components(self) -> list:
        """Return a list of connected components, each as a list of vertices."""
        visited = set()
        components = []
        for v in self._adj:
            if v not in visited:
                component = self.dfs(v)
                components.append(component)
                visited.update(component)
        return components

    def __repr__(self):
        lines = [f"  {v}: {nbrs}" for v, nbrs in self._adj.items()]
        return "Graph {\n" + "\n".join(lines) + "\n}"


# ──────────────────────────────────────────────
# Demo
# ──────────────────────────────────────────────

if __name__ == "__main__":
    g = Graph()
    edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5)]
    for u, v in edges:
        g.add_edge(u, v)

    print(g)
    print("BFS from 0:", g.bfs(0))
    print("DFS from 0 (iterative):", g.dfs(0))
    print("DFS from 0 (recursive):", g.dfs_recursive(0))

    print("\nShortest path 3 → 5:", g.bfs_shortest_path(3, 5))
    print("Shortest path 0 → 4:", g.bfs_shortest_path(0, 4))

    # Disconnected graph
    g2 = Graph()
    for u, v in [(1, 2), (2, 3), (4, 5)]:
        g2.add_edge(u, v)
    print("\nDisconnected graph components:", g2.connected_components())
