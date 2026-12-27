import json


def load_pyramid_data(filepath="data/pyramid_map.json"):
    """Memuat Dictionary metadata 10 ruangan piramida dari file JSON."""
    with open(filepath, "r", encoding="utf-8") as file:
        return json.load(file)


class Explorer:
    def __init__(self, start_room_id):
        self.current_room = start_room_id
        self.inventory = []  # Array List: inventaris harta karun pemain
        self.discovered_rooms = [start_room_id]  # Array List: ruangan yang ditemukan

    def move(self, target_room_id, valid_neighbors):
        """Hanya berpindah jika target ada di valid_neighbors."""
        if target_room_id not in valid_neighbors:
            return False
        self.current_room = target_room_id
        if target_room_id not in self.discovered_rooms:
            self.discovered_rooms.append(target_room_id)
        return True

    def collect_item(self, room_dict):
        """Tambahkan item ke inventory jika ada dan belum diambil; cegah duplikasi."""
        item = room_dict.get("item")
        if item:
            self.inventory.append(item)
            room_dict["item"] = None
            return item
        return None