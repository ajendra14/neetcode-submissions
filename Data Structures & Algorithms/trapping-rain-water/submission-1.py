class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        
        maxL, maxR = [0]*len(height), [0]*len(height)

        maxH=0
        for i in range(len(height)):
            maxL[i]= maxH
            maxH = max(maxH, height[i])
        
        maxH=0
        for i in range(len(height)-1, -1, -1):
            maxR[i]=maxH
            maxH= max(maxH, height[i])
        
        res=0
        for i in range(len(height)):
            res+=max(min(maxL[i],maxR[i])-height[i], 0)
        
        return res