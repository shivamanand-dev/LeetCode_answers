# 189. Rotate Array
def rotate(nums: list[int], k: int) -> None:
    n = len(nums)
    k = k % n
    print(k, n)
    extracted = nums[n - k : n]

    del nums[n - k : n]
    nums[:0] = extracted

    print(nums)


rotate([1, 2, 3, 4, 5, 6, 7], 3)
