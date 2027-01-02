class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        res = []
        arr = []
        candidates.sort()

        def dfs(i, total):
            if total == target:
                res.append(arr.copy())
                return 
            
            if i>=len(candidates) or total>target:
                return 
            

            #include 
            val = candidates[i]
            arr.append(val)
            dfs(i+1, total+val)
            arr.pop()

            #exclude current element
            j=i+1
            while j < len(candidates) and candidates[j] == val:
                j += 1
            
            dfs(j, total)


        dfs(0,0)
        return res




        