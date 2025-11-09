from collections import deque


def solution(maze, i, j):
    if i == 0 or i == len(maze)-1 or j == 0 or j == len(maze[0])-1:
        return maze[i][j] == '.'
    return False


def valid(maze, i, j):
    if i >= 0 and i < len(maze) and j >= 0 and j < len(maze[0]):
        return maze[i][j] == '.'


def nearestExit(maze: list[list[str]], entrance: list[int]) -> int:
    q = deque()
    q.append({"position": entrance, "moves": 0})
    while(q):
        curr = q.popleft()
        i,j = curr["position"]
        moves = curr["moves"]

        #up
        delta_i = i - 1
        if valid(maze, delta_i, j):
            q.append({"position": [delta_i, j], "moves": moves+1})
            if solution(maze, delta_i, j):
                return moves+1
        #down
        delta_i = i + 1
        if valid(maze, delta_i, j):
            q.append({"position": [delta_i, j], "moves": moves+1})
            if solution(maze, delta_i, j):
                return moves+1
        #left
        delta_j = j - 1
        if valid(maze, i, delta_j):
            q.append({"position": [i, delta_j], "moves": moves+1})
            if solution(maze, i, delta_j):
                return moves+1
        #right
        delta_j = j + 1
        if valid(maze, i, delta_j):
            q.append({"position": [i, delta_j], "moves": moves+1})
            if solution(maze, i, delta_j):
                return moves+1
    return -1