class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        openings = ['(', '{', '[']
        closings = [')', '}', ']'] 
        matches = dict(zip(closings, openings))
        for c in s:
            if c in openings:
                stack.append(c)
            if c in closings:
                if not stack:
                    return False
                if stack[-1] != matches[c]:
                    return False
                else:
                    stack.pop()
        return len(stack) == 0