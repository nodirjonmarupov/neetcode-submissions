class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if not nums:
            return -1
        def is_before(mid):
            return nums[mid]<target
        l,r=0,len(nums)-1

        if not is_before(l):
            if nums[l]==target:
                return l
            return -1
        if is_before(r):
            return -1
        
        while r-l>1:
            mid=(l+r)//2
            if is_before(mid):
                l=mid
            else:
                r=mid
        if nums[r]==target:
            return r
        return -1
        

    

        