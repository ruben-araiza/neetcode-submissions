class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = dict()

        for num in nums:
            if num not in result:
                result[num] = 0
            result[num] += 1
        a = sorted(result.items(), key=lambda x: x[1], reverse=True)
        return [e[0] for e in a][:k]