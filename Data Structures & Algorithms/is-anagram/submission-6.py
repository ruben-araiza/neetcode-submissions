from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        if s == t:
            return True
        
        size = len(s)

        A, B = Counter(s), Counter(t)

        for key, val in A.items():
            if key not in B:
                return False
            if B[key] != val:
                return False
        return True