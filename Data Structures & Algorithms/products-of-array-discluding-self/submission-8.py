class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        acc = 1
        forward_acc = []
        for n in nums:
            acc *= n
            forward_acc.append(acc)
        acc = 1
        backward_acc = []
        for n in reversed(nums):
            acc *= n
            backward_acc.append(acc)
        backward_acc.reverse()

        size = len(nums)
        result = list()

        for index, _ in enumerate(nums):
            if index == 0:
                result.append(
                    backward_acc[index + 1]
                )
            elif index == size - 1:
                result.append(
                    forward_acc[index - 1]
                )
            else:
                result.append(
                    forward_acc[index - 1] * backward_acc[index + 1]
                )
        return result