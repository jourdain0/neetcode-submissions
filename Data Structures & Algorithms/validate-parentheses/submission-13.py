class Solution:
    def isValid(self, s: str) -> bool:
        # We can use a stack to keep track of all opening
        # parantheses/brackets as it uses a first in last out
        # logic, which is what parantheses also follows.
        # We will also use a dictionary to correlate opening
        # parantheses with their closing ones.

        openToClose = {"(": ")", "[": "]", "{": "}"}
        stack = []

        for c in s:
            if c in "([{":
                stack.append(c)
            else:
                if not stack or c != openToClose[stack.pop()]:
                    return False
        
        return True if not stack else False