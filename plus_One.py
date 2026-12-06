# 66. Plus One


def plusOne(digits: list[int]) -> list[int]:
    r = len(digits) - 1

    while r >= 0:
        if digits[r] < 9:
            digits[r] += 1
            return digits
        elif digits[r] == 9:
            digits[r] = 0
        r -= 1

    return [1] + digits


print(plusOne([9, 9, 9]))
