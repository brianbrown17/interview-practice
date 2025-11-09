class Node():
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

cache = {}

def traverse(root, target, solutions):
    if root.value in cache:
        return cache[root.value]

    if root.value == target:
         return 1
    if root.value > target:
         return 0

    root.left = Node(root.value + 1)
    root.right = Node(root.value + 2)
    subtree_solutions = traverse(root.left, target, solutions) + traverse(root.right, target, solutions)
    if subtree_solutions > solutions:
        cache[root.value] = subtree_solutions - solutions
    return subtree_solutions
    

if __name__ == '__main__':
    target = 5
    tree_root = Node(0)
    solutions = traverse(tree_root, target, 0)
    print()
    print("found solutions", solutions)
