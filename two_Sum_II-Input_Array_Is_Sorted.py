# 167. Two Sum II - Input Array Is Sorted


def twoSum(numbers: list[int], target: int) -> list[int]:
    l, r = 0, len(numbers) - 1

    while l < r:
        sum = numbers[l] + numbers[r]

        if sum == target:
            return [l + 1, r + 1]
        elif sum < target:
            l += 1
        elif sum > target:
            r -= 1

    return []


print(twoSum([2, 7, 11, 15], 9))
