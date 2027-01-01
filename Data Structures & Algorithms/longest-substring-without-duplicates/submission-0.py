class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #abcxycab
        window = defaultdict(int)
        maxL=0
        l=0
        for r in range(len(s)):
            
            while window[s[r]]>0:
                window[s[l]]-=1
                l+=1
            
            window[s[r]]+=1
            maxL = max(maxL, r-l+1)
        
        return maxL