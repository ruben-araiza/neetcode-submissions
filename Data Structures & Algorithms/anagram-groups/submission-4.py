class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = dict() # better to use a default dict with []

        for s in strs:
            key = "".join(sorted(s))
            if key not in result:
                result[key] = []
            result[key].append(s)
        return list(result.values())