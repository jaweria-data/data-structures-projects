class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    # Q1: Insert nodes into BST
    def insert(self, root, key):
        if root is None:
            return Node(key)
        if key < root.key:
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)
        return root

    # Q1: In-order traversal to verify nodes are in sorted order
    def in_order(self, root):
        if root:
            self.in_order(root.left)
            print(root.key, end=" ")
            self.in_order(root.right)

    # Q2: Search for a value in the BST
    def search(self, root, key):
        if root is None or root.key == key:
            return root
        if key < root.key:
            return self.search(root.left, key)
        return self.search(root.right, key)

    # Q3: Delete nodes from BST
    def delete(self, root, key):
        if root is None:
            return root
        if key < root.key:
            root.left = self.delete(root.left, key)
        elif key > root.key:
            root.right = self.delete(root.right, key)
        else:
            # Node with only one child or no child
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            # Node with two children: Get the inorder successor
            min_larger_node = self.get_min(root.right)
            root.key = min_larger_node.key
            root.right = self.delete(root.right, min_larger_node.key)
        return root

    # Helper for delete: Find the smallest node in the right subtree
    def get_min(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    # Q4: Find the height of the BST
    def height(self, root):
        if root is None:
            return -1  # Height of an empty tree is -1
        left_height = self.height(root.left)
        right_height = self.height(root.right)
        return 1 + max(left_height, right_height)

# Main Execution
bst = BST()
values = [15, 10, 20, 8, 12, 16, 25]

# Q1: Insert nodes into BST
root = None
for value in values:
    root = bst.insert(root, value)

# Q1: Perform in-order traversal to verify insertion
print("Q1: In-order traversal after insertion:")
bst.in_order(root)
print("\n")

# Q2: Search for values in the BST
search_values = [12, 30]
print("Q2: Search Results")
for val in search_values:
    result = bst.search(root, val)
    print(f"Search for {val}: {'Found' if result else 'Not Found'}")

# Q3: Delete nodes and verify with in-order traversal
to_delete = [8, 25, 15]
for val in to_delete:
    root = bst.delete(root, val)
    print(f"\nQ3: In-order traversal after deleting {val}:")
    bst.in_order(root)

# Q4: Calculate and display the height of the BST
print(f"\nQ4: Height of the BST: {bst.height(root)}")
