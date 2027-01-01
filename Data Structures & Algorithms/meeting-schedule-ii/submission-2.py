"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0
        intervals.sort(key=lambda x:x.start)
        minHeap=[intervals[0].end]
        room=1
        for i in range(1,len(intervals)):
            if intervals[i].start<minHeap[0]:
                room+=1
                heapq.heappush(minHeap, intervals[i].end)
            else:
                heapq.heappop(minHeap)
                heapq.heappush(minHeap, intervals[i].end)
        return room

                