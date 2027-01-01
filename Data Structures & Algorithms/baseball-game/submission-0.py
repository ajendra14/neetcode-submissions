class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack=[]
        for c in operations:
            if c=='+':
                n1=stack[-1]
                n2=stack[-2]
                stack.append(n1+n2)
            elif c=='C':
                stack.pop()
            elif c=='D':
                stack.append(2*stack[-1])
            else:
                stack.append(int(c))
        
        return sum(stack)