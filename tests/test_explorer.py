import unittest
from models.data_model import Explorer, load_pyramid_data


class TestExplorer(unittest.TestCase):
    def setUp(self):
        self.data = load_pyramid_data("data/pyramid_map.json")
        self.explorer = Explorer(self.data["start_room"])

    def test_u04_reject_non_neighbor_move(self):
        neighbors = self.data["rooms"]["R1"]["neighbors"]
        self.assertFalse(self.explorer.move("R4", neighbors))
        self.assertFalse(self.explorer.move("R9", neighbors))
        self.assertEqual(self.explorer.current_room, "R1")

    def test_t03_empty_inventory_initially(self):
        self.assertEqual(len(self.explorer.inventory), 0)

    def test_t04_prevent_duplicate_item_collection(self):
        room_r2 = dict(self.data["rooms"]["R2"])
        first_try = self.explorer.collect_item(room_r2)
        second_try = self.explorer.collect_item(room_r2)
        self.assertEqual(first_try, "Koin Emas")
        self.assertIsNone(second_try)
        self.assertEqual(self.explorer.inventory.count("Koin Emas"), 1)


if __name__ == "__main__":
    unittest.main()