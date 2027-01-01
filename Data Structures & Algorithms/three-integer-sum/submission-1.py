class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        #[-4, -1,-1,0,1,2]
        res= []

        for i in range(len(nums)-2):
            l=i+1
            r=len(nums)-1
            n=nums[i]

            if n>0:
                break
            if i>0 and n==nums[i-1]:
                continue
            target = 0-n

            while l<r:
                if nums[l]+nums[r]<target:
                    l+=1
                elif nums[l]+nums[r]>target:
                    r-=1
                else:
                    res.append([n, nums[l], nums[r]])
                    l+=1
                    r-=1
                    while nums[l]==nums[l-1] and l<r:
                        l+=1
        
        return res



