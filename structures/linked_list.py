from models.node import Node


class VisitHistory:
    """Single Linked List mandiri untuk mencatat perjalanan aktual pemain."""
    def __init__(self):
        self.head = None
        self.tail = None

    def is_empty(self):
        return self.head is None

    def append(self, room_id):
        new_node = Node(room_id)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def to_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    def display(self):
        return self.to_list()
