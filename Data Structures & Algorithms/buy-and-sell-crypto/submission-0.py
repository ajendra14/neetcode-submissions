class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        L=0
        maxP=0
        for R in range(1,len(prices)):
            if prices[L]>prices[R]:
                L=R
                continue 
            maxP = max(prices[R]-prices[L],maxP)
        
        return maxP