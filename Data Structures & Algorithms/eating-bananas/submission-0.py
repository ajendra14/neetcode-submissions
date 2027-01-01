class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        res=r
        def hours(count):
            t=0
            for p in piles:
                t+= math.ceil(float(p)/count)
            return t


        while l<=r:
            mid=(l+r)//2

            if hours(mid)<=h:
                res=mid
                r=mid-1
            else:
                l=mid+1
        return res
                