class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack=[]
        maxA=0

        for i in range(len(heights)):
            start=i
            while stack and stack[-1][1]>heights[i]:
                idx, h = stack.pop()
                start=idx
                maxA=max(maxA, h*(i-idx))
            stack.append([start,heights[i]])
        
        for i,ht in stack:
            maxA= max(maxA, ht*(len(heights)-i))
        return maxA