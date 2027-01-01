class UnionFind:
    def __init__(self,n):
        self.par={i:i for i in range(n)}
        self.rank=[1]*n
    
    def find(self,n):
        p=self.par[n]
        while p!=self.par[p]:
            self.par[p]=self.par[self.par[p]]
            p=self.par[p]
        return p
    
    def union(self,n1,n2):
        p1,p2 = self.find(n1), self.find(n2)
        if p1==p2:
            return False
        if self.rank[p1]>self.rank[p2]:
            self.par[p2]=p1
        elif self.rank[p2]>self.rank[p1]:
            self.par[p1]=p2
        else:
            self.par[p2]=p1
            self.rank[p1]+=self.rank[p2]
        return True 
        

class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        minHeap = []
        for n1, n2, weight in edges:
            heapq.heappush(minHeap, [weight, n1, n2])
        
        uf= UnionFind(n)
        total=0
        mst=[]
        while len(mst)<n-1 and minHeap:
            w1, n1, n2 = heapq.heappop(minHeap)
            if uf.union(n1,n2)==False:
                continue 
            total+=w1
            mst.append([n1,n2])
        return total if len(mst)==n-1 else -1



















