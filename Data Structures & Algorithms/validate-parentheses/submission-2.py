class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        bracketMap = {'}':'{', ']':'[', ')':'('}

        for c in s:
            if c in bracketMap:
                if stack and bracketMap[c]==stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        
        return True if not stack else False