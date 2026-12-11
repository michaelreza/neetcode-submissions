class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best_buy = [0] * len(prices)
        max_profit = 0
        for i in range(1, len(prices)):
            max_profit = max(max_profit, prices[i] - prices[best_buy[i-1]])
            if prices[i] >= prices[best_buy[i-1]]:
                best_buy[i] = best_buy[i-1]
            else:
                best_buy[i] = i

        return max_profit