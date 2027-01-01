import heapq
class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        adj=defaultdict(list)
        for u, v, w in edges:
            adj[u].append([w,v])
            adj[v].append([w,u])
        
        minHeap=[]
        for w, nei in adj[0]:
            heapq.heappush(minHeap,[w,0,nei])
        visit=set()
        visit.add(0)
        mst=[]
        weight=0
        while minHeap:
            w1, n1, n2= heapq.heappop(minHeap)
            if n2 in visit:
                continue
            weight+=w1
            mst.append([n1,n2])
            visit.add(n2)
            for w2, nei in adj[n2]:
                if nei not in visit:
                    heapq.heappush(minHeap,[w2,n2, nei])

        return weight if len(visit)==n else -1

