class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if not stones:
            return 0
        maxHeap = [-x for x in stones]
        heapq.heapify(maxHeap)

        while len(maxHeap)>1:
            n1 = -1 * heapq.heappop(maxHeap)
            n2 = -1 * heapq.heappop(maxHeap)

            if abs(n1-n2)>0:
                heapq.heappush(maxHeap, -1*abs(n1-n2))
        
        return (-1*maxHeap[0]) if maxHeap else 0

