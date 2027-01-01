class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l,r = max(weights), sum(weights)
        res= r
        def getDays(wt):
            total= 0
            count=1
            for w in weights:
                if total+w>wt:
                    total=w
                    count+=1
                else:
                    total+=w
            return count

        while l<=r:
            m=(l+r)//2

            d = getDays(m)
            if d <= days:
                res= m
                r=m-1
            else:
                l=m+1
        
        return res 