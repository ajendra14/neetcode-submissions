class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj={i:[] for i in range(n)}
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        visit=set()
        def dfs(node):
            if node in visit:
                return 
            visit.add(node)
            for nei in adj[node]:
                if nei not in visit:
                    dfs(nei)
        
        c=0
        for i in range(n):
            if i not in visit:
                dfs(i)
                c+=1
        return c