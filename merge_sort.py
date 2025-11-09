
def merge(left, right):
    ptr_left = 0
    ptr_right = 0
    new_arr = []
    while ptr_left < len(left) or ptr_right < len(right):
        if ptr_left >= len(left):
            new_arr.append(right[ptr_right])
            ptr_right += 1
            continue
        if ptr_right >= len(right):
            new_arr.append(left[ptr_left])
            ptr_left += 1
            continue

        if left[ptr_left] <= right[ptr_right]:
            new_arr.append(left[ptr_left])
            ptr_left += 1
        else:
            new_arr.append(right[ptr_right])
            ptr_right += 1
    print("left", left)
    print("right", right)
    print("merged", new_arr)
    print("...")
    return new_arr

def mergesort(arr):
    if len(arr) == 1:
        return arr
    middle = len(arr) // 2
    left = arr[:middle]
    right = arr[middle:]
    return merge(mergesort(left), mergesort(right))

if __name__ == "__main__":
    arr = [7,2,8,13,4,6,9]
    mergesort(arr)