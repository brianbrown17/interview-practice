

class Node():
    def __init__(self, value):
        self.value = value
        self.next = None

def iterate_ll(root):
    curr = root
    while True:
        print(curr.value, end='')
        if curr.next == None:
            break
        else:
            print("->", end='')
            curr = curr.next
    print()

def reverse(root):
    last = None
    curr = root

    while True:
        next = curr.next
        if next == None:
            curr.next = last
            return curr
        curr.next = last
        last = curr
        curr = next


def main():
    node_1= Node(1)
    node_2 = Node(2) 
    node_1.next = node_2
    node_3 = Node(3) 
    node_2.next = node_3   
    node_4 = Node(4)
    node_3.next = node_4

    new_root = reverse(node_1)
    iterate_ll(new_root)

if __name__ == "__main__":
    main()
