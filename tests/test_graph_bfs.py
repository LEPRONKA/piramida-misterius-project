import unittest
from services.project_service import ProjectService
from structures.graph import PyramidGraph, bfs_path
from structures.queue import Queue


class TestGraphBfs(unittest.TestCase):
    def setUp(self):
        self.service = ProjectService("data/pyramid_map.json")

    def test_queue_fifo_and_size(self):
        q = Queue()
        self.assertTrue(q.is_empty())
        q.enqueue("R1")
        q.enqueue("R2")
        q.enqueue("R3")
        self.assertEqual(q.size(), 3)
        self.assertEqual(q.front(), "R1")
        self.assertEqual(q.rear(), "R3")
        self.assertEqual(q.dequeue(), "R1")
        self.assertEqual(q.dequeue(), "R2")
        self.assertEqual(q.size(), 1)

    def test_u01_bfs_shortest_path_r1_to_r9(self):
        path = bfs_path(self.service.graph, "R1", "R9")
        self.assertEqual(path, ["R1", "R3", "R6", "R8", "R9"])

    def test_u02_bfs_isolated_room_r10(self):
        path = bfs_path(self.service.graph, "R1", "R10")
        self.assertIsNone(path)

    def test_t05_bfs_same_room_and_unknown_id(self):
        self.assertEqual(bfs_path(self.service.graph, "R1", "R1"), ["R1"])
        ok, msg = self.service.find_shortest_path_bfs("R99")
        self.assertFalse(ok)
        self.assertIn("tidak ditemukan", msg)

    def test_graph_undirected_neighbors_copy(self):
        g = PyramidGraph()
        g.add_corridor("A", "B")
        neighbors = g.neighbors("A")
        neighbors.clear()
        self.assertEqual(g.neighbors("A"), ["B"])
        self.assertIn("A", g.neighbors("B"))


if __name__ == "__main__":
    unittest.main()
