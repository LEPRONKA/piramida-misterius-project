class Stack:
    """Implementasi Stack (LIFO) mandiri untuk backtracking dan DFS iteratif."""
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            return None
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


def dfs_traversal(graph, start):
    """
    DFS iteratif menggunakan Stack lokal dan set visited lokal.
    Mengembalikan tuple (visit_order, backtrack_log) tanpa mengubah state permainan.
    """
    if start not in graph.adj_list:
        return ([], [])

    visited = set()
    visit_order = []
    backtrack_log = []
    stack = Stack()

    visited.add(start)
    visit_order.append(start)
    stack.push(start)

    while not stack.is_empty():
        current = stack.peek()
        unvisited_neighbors = [n for n in graph.neighbors(current) if n not in visited]

        if unvisited_neighbors:
            next_room = unvisited_neighbors[0]
            visited.add(next_room)
            visit_order.append(next_room)
            stack.push(next_room)
        else:
            popped = stack.pop()
            if not stack.is_empty():
                backtrack_log.append(f"{popped}->{stack.peek()}")

    return (visit_order, backtrack_log)
