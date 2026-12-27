import unittest
from structures.stack import dfs_traversal
from services.project_service import ProjectService


class TestStackDfsHistory(unittest.TestCase):
    def setUp(self):
        self.service = ProjectService("data/pyramid_map.json")

    def test_u03_dfs_no_duplicate_visits(self):
        visit_order, _ = dfs_traversal(self.service.graph, "R1")
        self.assertEqual(len(visit_order), len(set(visit_order)))
        self.assertNotIn("R10", visit_order)

    def test_u05_bfs_does_not_alter_visit_history(self):
        self.assertEqual(self.service.history.display(), ["R1"])
        self.service.find_shortest_path_bfs("R9")
        self.assertEqual(self.service.history.display(), ["R1"])

    def test_t02_backtrack_at_start_room_safe(self):
        ok, _ = self.service.backtrack()
        self.assertFalse(ok)
        self.assertEqual(self.service.explorer.current_room, "R1")


if __name__ == "__main__":
    unittest.main()
