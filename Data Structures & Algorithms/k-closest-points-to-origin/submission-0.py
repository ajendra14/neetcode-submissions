class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        dist = []
        for i in range(len(points)):
            x, y = points[i]
            dis = (x**2 + y**2)**0.5
            dist.append([dis,i])


        heapq.heapify(dist)

        res=[]
        while k>0:
            d, idx = heapq.heappop(dist)
            res.append(points[idx])
            k-=1
        
        return res
        