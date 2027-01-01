class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        n=len(profit)
        dp=[[0]*(capacity+1) for _ in range(n+1)]
        
        for c in range(capacity+1):
            if c-weight[0]>=0:
                dp[0][c]= profit[0]
        
        for i in range(1,n):
            for j in range(capacity+1):
                dp[i][j]= dp[i-1][j]
                p=0
                if j-weight[i]>=0:
                    p= profit[i]+ dp[i-1][j-weight[i]]
                dp[i][j]=max(dp[i][j], p)
        return dp[n-1][capacity]
        
        
        
        
        
        def dfs(i,cap):
            if i>=len(profit):
                return 0
            
            maxP=dfs(i+1,cap)
            if cap-weight[i]>=0:
                p= profit[i]+ dfs(i+1,cap-weight[i])
                maxP= max(maxP, p)
            return maxP
        return dfs(0,capacity)

