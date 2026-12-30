from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list) # better to use a default dict with []

        for s in strs:
            key = "".join(sorted(s))
            result[key].append(s)
        return list(result.values())