class Solution:
    def isValid(self, s: str) -> bool:
        n = len(s)
        stack = []
        for i in s:
            if i in '({[':
                stack.append(i)
            else:
                if len(stack) == 0:
                    return False
                p = stack.pop()    
                if (i == ')' and p == '(') or \
                   (i == ']' and p == '[') or \
                   (i == '}' and p == '{'):
                   continue
                else:
                    return False
        return len(stack) == 0               

       

    

        