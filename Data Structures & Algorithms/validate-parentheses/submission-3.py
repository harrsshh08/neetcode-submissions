from collections import deque

class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) < 2:
            return False
        stack = deque()

        for i in range(len(s)):
            if s[i] == "{" or s[i] == "[" or s[i] == "(":
                stack.append(s[i])
            else:
                if len(stack) == 0:
                    return False
                if (s[i] == "}" and stack.pop() != "{") or (s[i] == "]" and stack.pop() != "[") or (s[i] == ")" and stack.pop() != "("):
                    return False

        return len(stack) == 0
