from typing import Optional
from collections import deque

# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def cloneGraph(self, node:Node) -> Node:
        if not node: 
            return node

        q = deque([node])
        clones = {}
        while q:
            curr = q.popleft()
            if curr.val not in clones.keys():
                clones[curr.val] = Node(curr.val, [])

            for n in curr.neighbors:
                if n.val not in clones.keys():
                    clones[n.val] = Node(n.val, [])
                    q.append(n)
                clones[curr.val].neighbors.append(clones[n.val])
            
            print("deque length", len(q))
            print("clones")
            for k in clones.keys():
                print(clones[k].val)
                print([ j.val for j in clones[k].neighbors ])
                print("...")
            print("===================")

        return clones[1]
    
nodes = {}
adj_list = [[2,4],[1,3],[2,4],[1,3]]
    
if __name__ == "__main__":
    nodes = { i+1: Node(i+1, []) for i in range(len(adj_list)) }  

    for i in range(len(adj_list)):
        for k in adj_list[i]:
            nodes[i+1].neighbors.append(nodes[k])

    sol = Solution()
    sol.cloneGraph(nodes[1])