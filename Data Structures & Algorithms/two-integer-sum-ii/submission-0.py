class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        low, high = 0, len(numbers) - 1

        while low < high:
            current = numbers[low] + numbers[high]

            if current < target:
                low += 1
            elif current > target:
                high -= 1
            else:
                return [low + 1, high + 1]
