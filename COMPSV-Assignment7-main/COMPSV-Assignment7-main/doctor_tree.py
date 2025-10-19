class DoctorNode:
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None

class DoctorTree:
    def __init__(self):
        self.root = None

    def insert(self, parent_name, child_name, side):
        def find_node(current, name):
            if current is None:
                return None
            if current.name == name:
                return current
            return find_node(current.left, name) or find_node(current.right, name)

        parent = find_node(self.root, parent_name)
        if not parent:
            print(f"Error: Parent '{parent_name}' not found.")
            return

        if side not in ("left", "right"):
            print(f"Error: Invalid side '{side}'. Use 'left' or 'right'.")
            return

        new_node = DoctorNode(child_name)
        if side == "left":
            if parent.left is None:
                parent.left = new_node
            else:
                print(f"Error: Left child of '{parent_name}' already exists.")
        elif side == "right":
            if parent.right is None:
                parent.right = new_node
            else:
                print(f"Error: Right child of '{parent_name}' already exists.")

    def preorder(self, node):
        if node is None:
            return []
        return [node.name] + self.preorder(node.left) + self.preorder(node.right)

    def inorder(self, node):
        if node is None:
            return []
        return self.inorder(node.left) + [node.name] + self.inorder(node.right)

    def postorder(self, node):
        if node is None:
            return []
        return self.postorder(node.left) + self.postorder(node.right) + [node.name]

# Test your DoctorTree and DoctorNode classes here

if __name__ == "__main__":
    tree = DoctorTree()
    tree.root = DoctorNode("Dr. Croft")

    tree.insert("Dr. Croft", "Dr. Goldsmith", "right")
    tree.insert("Dr. Croft", "Dr. Phan", "left")
    tree.insert("Dr. Phan", "Dr. Carson", "right")
    tree.insert("Dr. Phan", "Dr. Morgan", "left")

    print(tree.preorder(tree.root))

    print(tree.inorder(tree.root))

    print(tree.postorder(tree.root))