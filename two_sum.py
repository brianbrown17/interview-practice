# first elem is original index, second is value
def create_new(nums):
    new_list = []
    for i in range(len(nums)):
        new = (i, nums[i])
        new_list.append(new)
    return new_list


def quick_sort(nums):
    if len(nums) <= 1:
        return nums
    pivot = nums[-1]

    left = [k for k in nums[:-1] if k[1] <= pivot[1]]
    right = [j for j in nums[:-1] if j[1] > pivot[1]]
    return quick_sort(left) + [pivot] + quick_sort(right)


def two_sum(nums, target) -> list[int]:
    new = create_new(nums)
    new = quick_sort(new)
    l = 0
    r = len(new) -1
    while l < r:
        l_value = new[l][1]
        r_value = new[r][1]
        sum = l_value + r_value
        if sum == target:
            return [new[l][0], new[r][0]]
        elif sum < target:
            l += 1
        else:
            r -= 1
    

if __name__ == '__main__':
    nums = [11, 7, 2, 15]
    target = 9
    print(two_sum(nums, target))