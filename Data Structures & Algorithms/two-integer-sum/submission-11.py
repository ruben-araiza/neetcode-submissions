class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = dict()

        for index, num in enumerate(nums): 
            lookup = target - num
            if lookup in seen:
                return [seen[lookup], index]
            seen[num] = index
