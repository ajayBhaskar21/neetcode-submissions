class Solution:
    def isValid(self, s: str) -> bool:

        if len(s) == 1:
            return False
        stack = []

        for ch in s:

            if ch in '{[(':

                stack.append(ch)
            else:
                if ch == '}' and stack[-1] != '{':
                    return False
                if ch == ']' and stack[-1] != '[':
                    return False
                if ch == ')' and stack[-1] != '(':
                    return False
                stack.pop()
        return len(stack) == 0




        


        