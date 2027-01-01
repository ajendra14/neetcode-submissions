class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #abcxycab
        window = defaultdict(int)
        L=0
        maxL=0
        for R in range(len(s)):

            while window[s[R]]>0:
                window[s[L]]-=1
                L+=1
            
            window[s[R]]+=1
            maxL= max(maxL, (R-L+1))
        
        return maxL