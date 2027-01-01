class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        '''
        1,5,1,4,-3,5,3,6,7
        Monotonically decreasing Deque 
        '''

        q=deque()
        l=0
        res=[]
        for r in range(len(nums)):
            while q and nums[r]> nums[q[-1]]:
                q.pop()
            
            q.append(r)
            
            if l>q[0]:
                q.popleft()
            
            if r>=k-1:
                res.append(nums[q[0]])
                l+=1
        return res
