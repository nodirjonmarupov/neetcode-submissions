class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        l,r=0,len(nums)

        def is_before(i):
            return nums[i]<target
        
        while l<r:
            mid=(l+r)//2
            if is_before(mid):
                l=mid+1
            else:
                r=mid
        
        return l
        
    
        