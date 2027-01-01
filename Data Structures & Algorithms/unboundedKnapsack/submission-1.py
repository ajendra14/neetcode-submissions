class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        n,m = len(profit), capacity
        dp=[[0]*(m+1) for _ in range(n)]
        for c in range(m+1):
            if c-weight[0]:
                dp[0][c]= (c//weight[0])*profit[0]
            
        for i in range(n):
            for j in range(m+1):
                dp[i][j]= dp[i-1][j]
                p=0
                if j-weight[i]>=0:
                    p= profit[i]+dp[i][j-weight[i]]
                dp[i][j]= max(dp[i][j],p)
        return dp[n-1][m]
        
        
        
        def dfs(i,cap):
            if i==len(profit):
                return 0
            
            maxP= dfs(i+1, cap)
            if cap-weight[i]>=0:
                p= profit[i]+ dfs(i, cap-weight[i])
                maxP= max(maxP,p)
            return maxP
        return dfs(0,capacity)