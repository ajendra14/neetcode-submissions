class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:


        def dfs(i,cap):
            if i>=len(profit):
                return 0
            
            maxP=dfs(i+1,cap)
            if cap-weight[i]>=0:
                p= profit[i]+ dfs(i+1,cap-weight[i])
                maxP= max(maxP, p)
            return maxP
        return dfs(0,capacity)

