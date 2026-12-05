# 392. Is Subsequence
def isSubsequence(s: str, t: str) -> bool:
    l, r = 0, 0
    flag = False
    if len(s) == 0 and len(t) != 0 or len(s) == 0 and len(t) == 0:
        return True
    else:
        while r < len(t):
            if s[l] == t[r]:
                if l == len(s) - 1:
                    return True
                l += 1
                r += 1

            else:
                r += 1

        return flag


print(isSubsequence("", "ahbgdc"))
