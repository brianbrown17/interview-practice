# https://leetcode.com/problems/check-if-there-is-a-valid-path-in-a-grid/

from queue import Queue

opts = {
    1: ["Left", "Right"],
    2: ["Top", "Bottom"],
    3: ["Left", "Bottom"],
    4: ["Right", "Bottom"],
    5: ["Left", "Top"],
    6: ["Right", "Top"]
}

def get_exit(entrances, opt):
    for dir in opt:
        if dir not in entrances:
            return dir
    return None

def entrance_valid(entrances, opt):
    for dir in entrances:
        if dir in opt:
            return True
    return False

def hasValidPath(grid: list[list[int]]) -> bool:
    i = 0
    j = 0
    current = grid[i][j]

    num_col = len(grid[0])
    num_row = len(grid)
    entrances = ["Left", "Top"]

    q = Queue()

    while not q.empty():
        print("i", i)
        print("j", j)
        exit = get_exit(entrances, opts[current])
        print("exiting", exit)
        if exit == None:
            print("no exit")
            return False
        elif exit == "Left":
            j -= 1
            entrances = ["Right"]
        elif exit == "Right":
            j += 1
            entrances = ["Left"]
        elif exit == "Top":
            i -= 1
            entrances = ["Bottom"]
        elif exit == "Bottom":
            i += 1
            entrances = ["Top"]
        
        if i < 0 or j < 0 or i >= num_row or j >= num_col:
            print("out of bounds")
            return False

        current = grid[i][j]
        print("current", current)

        if not entrance_valid(entrances, opts[current]):
            print("invalid")
            return False
        
        if i == num_row-1 and j == num_col-1:
            return True
    return False

if __name__ == "__main__":
    grid = [[1,1,2]]
    print(hasValidPath(grid=grid))


# do this with DFS (stack) collections.deque