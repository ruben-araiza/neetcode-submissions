class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # two pointer lookup

        l, r = 0, 0
        current_max = 0
        while r < len(prices):
            profit = prices[r] - prices[l]
            current_max = max(current_max, profit)

            if profit > 0:
                r = r + 1
            else:
                l = r
                r = l + 1
        return current_max
