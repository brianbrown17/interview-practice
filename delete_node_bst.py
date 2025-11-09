class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def deleteNode(self, root: TreeNode, key: int) -> TreeNode:
    if root == None:
        return None
    if key > root.val:
        root.right = self.deleteNode(root.right, key)
    elif key < root.val:
        root.left = self.deleteNode(root.left, key)
    else:
        if root.left == None and root.right == None:
            return None
        elif root.right == None:
            return root.left
        elif root.left == None:
            return root.right
        
        ptr = root.right
        while ptr.left != None:
            ptr = ptr.left
        ptr.left = root.left
        return ptr
    
    return root

def insert_node(root, node):
    if root == None:
        return node

    if node.val > root.val:
        root.right = insert_node(root.right, node)
    else:
        root.left = insert_node(root.left, node)
    
    return root

def inorder_traversal(root):
    print(root.val)

    if root.left != None:
        inorder_traversal(root.left)



if __name__ == "__main__":
    bst = [5,3,6,2,4,None, 7]
    root = None
    root = TreeNode(bst[0], None, None)
    bst.pop(0)

    for n in bst:
        tmp_node = TreeNode(n, None, None)
        root = insert_node(root, tmp_node)
