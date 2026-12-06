# 217. Contains Duplicate


def containsDuplicate(nums: list[int]) -> bool:
    return len(nums) > len(set(nums))


print(containsDuplicate([1, 2, 3, 4]))
