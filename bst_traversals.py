
class Node():
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def init_tree():
    root = Node(1)
    root.left = Node(2)
    root.left.left = Node(4)
    root.left.right = Node(5)
    root.right = Node(3)
    root.right.left = Node(6)
    root.right.right = Node(7)

    return root

def inorder_traversal(root):
    if root.left != None:
        inorder_traversal(root.left)
    
    print("Node:", root.value)

    if root.right != None:
        inorder_traversal(root.right)

def preorder_traversal(root):
    print("Node:", root.value)

    if root.left != None:
        preorder_traversal(root.left)

    if root.right != None:
        preorder_traversal(root.right)

def postorder_traversal(root):
    if root.left != None:
        postorder_traversal(root.left)

    if root.right != None:
        postorder_traversal(root.right)

    print("Node:", root.value)


if __name__ == '__main__':
    root = init_tree()
    print("Inorder Traversal:")
    inorder_traversal(root)
    print("Preorder Traversal:")
    preorder_traversal(root)
    print("Postorder Traversal:") 
    postorder_traversal(root)