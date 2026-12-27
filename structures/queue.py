class _QueueNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    """Implementasi Queue (FIFO) mandiri untuk mendukung algoritma BFS."""

    def __init__(self):
        self._head = None
        self._tail = None
        self._size = 0

    def enqueue(self, item):
        node = _QueueNode(item)
        if self._tail is None:
            self._head = node
            self._tail = node
        else:
            self._tail.next = node
            self._tail = node
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            return None
        node = self._head
        self._head = self._head.next
        if self._head is None:
            self._tail = None
        self._size -= 1
        return node.data

    def front(self):
        if self.is_empty():
            return None
        return self._head.data

    def rear(self):
        if self.is_empty():
            return None
        return self._tail.data

    def is_empty(self):
        return self._head is None

    def size(self):
        return self._size
