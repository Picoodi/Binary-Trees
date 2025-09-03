from NodeClass import Node

# a recursive function that prints the trees data
def print_tree_data(Node, depth=0):
    print(depth, "  ", Node.value, "  ", Node.name)
    if Node.left:
        print_tree_data(Node.left, depth + 1)
    if Node.right:
        print_tree_data(Node.right, depth + 1)