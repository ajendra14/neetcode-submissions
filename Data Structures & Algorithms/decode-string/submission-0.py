class Solution:
    def decodeString(self, s: str) -> str:
        def generate(str2, n):
            str_final=''    
            for _ in range(n):
                str_final+=str2
            return str_final
        stack=[]
        digit=''
        str1=''
        for c in s:
            
            if c.isdigit():
                digit+=c
            elif c=='[':
                stack.append(digit)
                digit=''
            elif c==']':
                while stack and not stack[-1].isdigit():
                    str1=stack.pop()+str1
                n=int(stack.pop())
                
                str_final= generate(str1,n)
                stack.append(str_final)
                str1=''
            else:
                stack.append(c)

        return ''.join(stack)