# 1089. Duplicate Zeros


def duplicateZeros(arr: list[int]) -> None:
    n, i = len(arr), 0
    while i < n:
        if arr[i] == 0:
            arr.insert(i, 0)
            arr.pop()
            i += 2
        else:
            i += 1
    print(arr)


duplicateZeros([1, 0, 2, 3, 0, 4, 5, 0])
