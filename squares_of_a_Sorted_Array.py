# 977. Squares of a Sorted Array


def sortedSquares(nums: list[int]) -> list[int]:
    n = len(nums)
    squared_arr = [0] * n

    l = 0
    r = n - 1
    i = n - 1
    #     Why initialize i = n - 1?
    # Because we are finding the largest squared element first, so we need to fill the result array from right to left.

    while l <= r:
        if nums[l] ** 2 > nums[r] ** 2:
            squared_arr[i] = nums[l] ** 2
            l += 1
        else:
            squared_arr[i] = nums[r] ** 2
            r -= 1

        i -= 1

    return squared_arr


print(sortedSquares([-4, -1, 0, 3, 10]))
