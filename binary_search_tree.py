class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

class BinarySearchTree:
    """
    Demonstrates working with non-linear data structures.
    Includes insertion and inorder traversal.
    """
    def __init__(self):
        self.root = None

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
        else:
            self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if key < node.val:
            if node.left is None:
                node.left = Node(key)
            else:
                self._insert_recursive(node.left, key)
        else:
            if node.right is None:
                node.right = Node(key)
            else:
                self._insert_recursive(node.right, key)

    def inorder_traversal(self, root):
        res = []
        if root:
            res = self.inorder_traversal(root.left)
            res.append(root.val)
            res = res + self.inorder_traversal(root.right)
        return res

if __name__ == "__main__":
    bst = BinarySearchTree()
    elements = [50, 30, 20, 40, 70, 60, 80]
    
    print("Inserting elements into BST:", elements)
    for el in elements:
        bst.insert(el)
        
    print("Inorder Traversal (Sorted Order):")
    print(bst.inorder_traversal(bst.root))
