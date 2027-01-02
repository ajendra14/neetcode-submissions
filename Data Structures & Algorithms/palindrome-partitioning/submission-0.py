class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        arr = []

        def isPalin(word):
            return word==word[::-1]

        def dfs(i):
            if i == len(s):
                res.append(arr.copy())
                return 
            
            for j in range(i, len(s)):
                sub = s[i:j+1]

                if isPalin(sub):
                    arr.append(sub)
                    dfs(j+1)
                    arr.pop()
        
        dfs(0)
        return res