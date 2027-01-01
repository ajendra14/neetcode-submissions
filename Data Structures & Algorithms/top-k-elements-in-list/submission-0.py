class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter={}
        for n in nums:
            if n not in counter:
                counter[n]=1
            else:
                counter[n]+=1
        res=[]
        for i in range(k):
            curr_max = max(counter, key=counter.get)
            res.append(curr_max)
            counter.pop(curr_max)
        return res