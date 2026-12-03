class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        min_price = float("inf")

        for i in range(len(prices)):
            curr = prices[i] - min_price

            if curr < 0:
                min_price = prices[i]

            else:
                max_profit = max(curr, max_profit)

        return max_profit