class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = [] 
        arr = []

        used = set()

        def dfs():
            if len(arr) == len(nums):
                res.append(arr.copy())
                return 
            
            for i in range(len(nums)):
                if i in used:
                    continue 
                
                arr.append(nums[i])
                used.add(i)

                dfs()

                arr.pop()
                used.remove(i)
            
        dfs()
        return res