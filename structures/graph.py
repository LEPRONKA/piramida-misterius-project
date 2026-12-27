from structures.queue import Queue


class PyramidGraph:
    """Representasi peta piramida tak berbobot menggunakan Adjacency List."""

    def __init__(self):
        self.adj_list = {}

    def add_room(self, room_id):
        if room_id not in self.adj_list:
            self.adj_list[room_id] = []

    def add_corridor(self, room_a, room_b):
        self.add_room(room_a)
        self.add_room(room_b)
        if room_b not in self.adj_list[room_a]:
            self.adj_list[room_a].append(room_b)
        if room_a not in self.adj_list[room_b]:
            self.adj_list[room_b].append(room_a)

    def neighbors(self, room_id):
        return list(self.adj_list.get(room_id, []))

    def has_room(self, room_id):
        return room_id in self.adj_list


def bfs_path(graph, start, goal):
    """
    Mencari jalur dengan jumlah lorong paling sedikit menggunakan Queue FIFO.
    Mengembalikan list[str] jika ditemukan, atau None jika tidak terjangkau.
    """
    if not graph.has_room(start) or not graph.has_room(goal):
        return None
    if start == goal:
        return [start]

    visited = {start}
    parent = {start: None}
    queue = Queue()
    queue.enqueue(start)

    found = False
    while not queue.is_empty():
        current = queue.dequeue()
        if current == goal:
            found = True
            break

        for neighbor in graph.neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.enqueue(neighbor)

    if not found:
        return None

    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()
    return path
