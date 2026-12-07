class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # At each point we can calculate the profit we can make by that day
        # and decide if that day should be a buy point if its the minimum
        # price we have seen so far
        minPrice, maxProfit = prices[0], 0

        for p in prices:
            maxProfit = max(maxProfit, p - minPrice)
            minPrice = min(minPrice, p)
        
        return maxProfit