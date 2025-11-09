def bruteMaxArea(height: list[int]) -> int:
    length = len(height)
    volumn = 0
    #calculate all possible combinations, and compare one by one:
    for position1 in range(0,length):
        for position2 in range (position1 + 1, length):
            if min(height[position1],height[position2])*(position2 - position1) >=volumn:
                volumn = min(height[position1],height[position2])*(position2 - position1)
            else:
                volumn = volumn
    return volumn


def maxArea(height: list[int]) -> int:
    pointerOne, pointerTwo = 0, len(height)-1
    maxVolumn = 0
    #Move left or right pointer one step for whichever is smaller
    while pointerOne != pointerTwo:
        if height[pointerOne] <= height[pointerTwo]:
            maxVolumn = max(height[pointerOne]*(pointerTwo - pointerOne), maxVolumn)
            pointerOne += 1
        else:
            maxVolumn = max(height[pointerTwo]*(pointerTwo - pointerOne), maxVolumn)
            pointerTwo -= 1
    return maxVolumn


if __name__ == "__main__":
    l = [3, 11, 5, 15, 7, 4, 9]
    print(bruteMaxArea(l))
    print(maxArea(l))