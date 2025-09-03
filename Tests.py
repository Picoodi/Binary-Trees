# Test code to create some data and see if it works
from Tree_Functions import print_tree_data
from NodeClass import Node

root = Node(0, "Root")
root.create_left_child(1, "left")
root.left.create_left_child(2, "childleft")
root.create_right_child(10, "right")
root.right.create_right_child(11, "childright")
root.right.right.create_left_child(29, "childrightrightleft")
root.left.create_right_child(31, "childleftright")
print_tree_data(root)