from models.data_model import Explorer, load_pyramid_data
from structures.graph import PyramidGraph, bfs_path
from structures.linked_list import VisitHistory
from structures.stack import Stack, dfs_traversal


class ProjectService:
    """Integrasi alur eksplorasi, BFS, DFS, backtracking, dan status permainan."""

    def __init__(self, json_path="data/pyramid_map.json"):
        data = load_pyramid_data(json_path)
        self.rooms = data["rooms"]
        self.start_room = data["start_room"]
        self.goal_room = data["goal_room"]

        self.graph = PyramidGraph()
        for room_id, details in self.rooms.items():
            self.graph.add_room(room_id)
            for neighbor in details.get("neighbors", []):
                if neighbor in self.rooms:
                    self.graph.add_corridor(room_id, neighbor)

        self.explorer = Explorer(self.start_room)
        self.backtrack_stack = Stack()
        self.history = VisitHistory()
        self.history.append(self.start_room)
        if self.start_room in self.rooms:
            self.rooms[self.start_room]["visited"] = True

    def move_player(self, target_room_id):
        target = (target_room_id or "").strip().upper()
        current = self.explorer.current_room
        valid_neighbors = self.graph.neighbors(current)

        if target not in self.rooms:
            return False, f"ID ruangan '{target}' tidak ditemukan di peta."
        if not self.explorer.move(target, valid_neighbors):
            return False, f"Tidak bisa pindah ke {target}! Bukan lorong tetangga dari {current}."

        self.backtrack_stack.push(current)
        self.history.append(target)
        self.rooms[target]["visited"] = True

        msg = f"Berhasil pindah ke {self.rooms[target]['name']} ({target})."
        if self.rooms[target].get("is_dead_end"):
            msg += " [Peringatan: Ini jalan buntu!]"
        return True, msg

    def collect_current_item(self):
        return self.explorer.collect_item(self.rooms[self.explorer.current_room])

    def backtrack(self):
        prev_room = self.backtrack_stack.pop()
        if prev_room is None:
            return False, "Sudah berada di titik awal, tidak bisa mundur lagi."
        self.explorer.current_room = prev_room
        self.history.append(prev_room)
        return True, f"Mundur 1 langkah ke {self.rooms[prev_room]['name']} ({prev_room})."

    def find_shortest_path_bfs(self, goal_room_id):
        goal = (goal_room_id or "").strip().upper()
        if goal not in self.rooms:
            return False, f"ID ruangan '{goal}' tidak ditemukan di peta."

        path = bfs_path(self.graph, self.explorer.current_room, goal)
        if path is None:
            return False, f"Tidak ada jalur menuju {goal} (ruangan terisolasi)."
        return True, path

    def explore_dfs(self):
        return dfs_traversal(self.graph, self.explorer.current_room)
