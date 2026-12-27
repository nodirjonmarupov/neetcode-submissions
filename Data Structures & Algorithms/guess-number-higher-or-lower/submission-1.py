# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        l,r=1,n
        def is_before(mid):
            
            return guess(mid) >= 0
        
        if is_before(r):
            return r
        while r-l>1:
            mid=(l+r)//2
            if is_before(mid):
                l=mid
            else:
                r=mid
        return l
       
        