from typing import List

class Node:
    def __init__(self, value=None, children=[]):
        self.value: str = value
        self.children: List[Node] = children

class Trie:
    def __init__(self):
        self.root: List[Node] = []
    

    def _nodes_contain_value(self, nodes, value) -> bool:
        for n in nodes:
            if n.value == value:
                return True
        return False

    def _get_node_from_value(self, nodes, value) -> Node:
        for n in nodes:
            if n.value == value:
                return n
        return None
    

    def _print(self, nodes):
        for n in nodes:
            print(n.value)
            self._print(n.children)


    def print(self):
        self._print(self.root)


    def insert(self, value) -> None:
        if len(value) == 0:
            return
        
        if self.root == None or not self._nodes_contain_value(self.root, value[0]):
            last = Node()
            current = Node()
            for c in reversed(value):
                last = current
                current = Node(value=c, children=[last])
            self.root.append(current)
        else:
            current = self._get_node_from_value(self.root, value[0])
            for i in range(1,len(value)):
                match = self._get_node_from_value(current.children, value[i])
                if match:
                    print("match", value[i])
                    current = match
                else:
                    print("not match")
                    return
                

if __name__ == '__main__':
    t = Trie()
    t.insert("word")
    t.insert("wordy")
