class Solution:
    def maxArea(self, height: List[int]) -> int:
        l,r = 0, len(height)-1
        nums=height
        maxArea = 0
        while l<r:
            area= (r-l)*min(nums[l],nums[r])
            maxArea = max(area, maxArea)

            if nums[l]<nums[r]:
                l+=1
            else:
                r-=1
        return maxArea