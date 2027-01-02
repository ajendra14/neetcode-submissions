class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        arr = []

        def dfs(open, close):
            if open == close == n:
                res.append("".join(arr))
                return 
            
            if open<n:
                arr.append("(")
                dfs(open+1, close)
                arr.pop()
            
            if close < open:
                arr.append(")")
                dfs(open, close+1)
                arr.pop()
            
        dfs(0,0)
        return res
