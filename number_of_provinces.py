from collections import deque

def findCircleNum(isConnected: list[list[int]]) -> int:
    visited = [0 for z in range(len(isConnected))]
    provinces = 0
    q = deque()
    for i in range(len(isConnected)):
        q.append(i)
        if visited[i] == 0:
            provinces += 1
        while(q):
            curr = q.pop()
            if visited[curr] != 1:
                visited[curr] = 1
                for j in range(len(isConnected[curr])):
                    if curr != j and isConnected[curr][j] == 1:
                        q.append(j)
                        hasNeighbors = True
    return provinces