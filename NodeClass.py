# the Node Class with Functions to create and update the Node
class Node():
    def __init__(self, value: float, name: str) -> None:
        self.value = value
        self.left = None
        self.right = None
        self.name = name

    def change_value(self, x):
        self.value = x

    def create_left_child(self, x, name):
        self.left = Node(x, name)

    def create_right_child(self, x, name):
        self.right = Node(x, name)
