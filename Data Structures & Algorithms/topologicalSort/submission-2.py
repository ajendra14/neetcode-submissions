class Solution:
    def topologicalSort(self, n: int, edges: List[List[int]]) -> List[int]:
        adj= defaultdict(list)
        for u,v in edges:
            adj[u].append(v)
        res=[]
        visit=set()
        cycle=set()

        def dfs(node):
            if node in visit:
                return True
            if node in cycle:
                return False
            cycle.add(node)
            for nei in adj[node]:
                if dfs(nei)==False:
                    return False
            cycle.remove(node)
            visit.add(node)
            res.append(node)
            return True
        for i in range(n):
            if dfs(i)==False:
                return []
        return res[::-1]