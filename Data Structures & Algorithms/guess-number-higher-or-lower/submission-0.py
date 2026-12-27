# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        l, r = 1, n
        while r - l > 1:
            mid = l + (r - l) // 2
            res = guess(mid)
            if res <= 0:
                r = mid      # mid >= pick
            else:
                l = mid      # mid < pick
        return l if guess(l) == 0 else r
    

        