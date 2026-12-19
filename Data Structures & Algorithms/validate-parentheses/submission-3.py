class Solution:
    def isValid(self, s: str) -> bool:

        if len(s) == 1:
            return False
        stack = []

        for ch in s:

            if ch in '{[(':

                stack.append(ch)
            else:
                if ch == '}' and (len(stack) == 0 or stack[-1] != '{'):
                    return False
                if ch == ']' and (len(stack) == 0 or stack[-1] != '['):
                    return False
                if ch == ')' and (len(stack) == 0 or stack[-1] != '('):
                    return False

                stack.pop()
        return len(stack) == 0




        


        