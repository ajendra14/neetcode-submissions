class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        L=0
        maxP=0
        for R in range(len(prices)):

            if prices[L]>prices[R]:
                L=R
                continue
            maxP = max(maxP, (prices[R]-prices[L]))
        
        return maxP