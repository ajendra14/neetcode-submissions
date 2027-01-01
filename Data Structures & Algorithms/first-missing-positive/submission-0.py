class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            if nums[i]<0:
                nums[i]=0
        
        for i in range(len(nums)):
            val = abs(nums[i])
            if 1<=val<=len(nums):
                if nums[val-1]>0:
                    nums[val-1] = -1*nums[val-1]
                elif nums[val-1]==0:
                    nums[val-1] = -1*(len(nums)+1)
        
        for i in range(1, len(nums)+1):
            if nums[i-1]>=0:
                return i
        
        return len(nums)+1

        
        
        
        n=len(nums)
        seen = [False]*n

        for num in nums:
            if num>0 and num<=n:
                seen[num-1]=True
        
        for i in range(1,n+1):
            if seen[i-1]==False:
                return i
        return n+1