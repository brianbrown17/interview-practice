class Node():
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


class Tree():
    def __init__(self, root: Node):
        self.root = root


def validate_subtree(root: Node) -> tuple[bool, int]:
    if not root:
        return (True, None)

    left_valid, left_max = validate_subtree(root.left)
    if not left_valid:
        return (False, None)
    if left_max and left_max >= root.value:
         return (False, None)
    
    right_valid, right_max = validate_subtree(root.right)
    if not right_valid:
        return (False, None)
    if right_max:
        if right_max <= root.value:
            return (False, None)
        return (True, right_max)

    return (True, root.value)

if __name__ == '__main__':
    bst = [0, 20, 25, 30, 5, 15, None, 35]
    for i in range(len(bst)-1, 0, -1):
        tmp = Node(bst[i])
        if 2*i < len(bst):
            tmp.left = bst[2*i]
        if 2*i+1 < len(bst):
            tmp.right = bst[2*i+1]
        bst[i] = tmp
    
    print(bst)
    print(validate_subtree(bst[1]))

    


        

#        20
#        /  \
#      10    30
#     /  \     \
#    5   15    45
#             /
#           35
        #  /
        # 32     n = 35