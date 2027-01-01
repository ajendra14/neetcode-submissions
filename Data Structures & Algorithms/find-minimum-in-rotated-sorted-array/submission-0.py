class Solution:
    def findMin(self, nums: List[int]) -> int:
        if nums[0]<nums[-1]:
            return nums[0]
        
        l,r = 0, len(nums)-1
        cur_min= float("inf")
        while l<=r:
            m=(l+r)//2
            cur_min= min(cur_min, nums[m])

            if nums[m] > nums[r]:
                l=m+1
            else:
                r=m-1
        return cur_min