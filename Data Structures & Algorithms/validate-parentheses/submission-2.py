class Solution:
    def isValid(self, s: str) -> bool:
        mapping = {")": "(", "}": "{", "]": "["}

        stack = []
        for sign in s:
            if sign not in mapping:
                stack.append(sign)
            else:
                if len(stack) > 0 and stack[-1] == mapping[sign]:
                    stack.pop()
                else:
                    return False
        
        return len(stack) == 0