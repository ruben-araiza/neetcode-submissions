class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        size = len(nums)
        ordered_nums = [(num, index) for index, num in enumerate(nums) ]
        ordered_nums.sort()
        low, high = 0, size - 1

        while low < high:
            lookup = ordered_nums[high][0] + ordered_nums[low][0]
            if lookup == target:
                return [
                    min(ordered_nums[high][1],ordered_nums[low][1]),
                    max(ordered_nums[high][1], ordered_nums[low][1]),
                ]
            elif lookup < target:
                low += 1
            else:
                high -= 1
