class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        counter={}
        for n in nums:
            counter[n]=1+counter.get(n,0)
            if counter[n]>1:
                return True 

        return False