class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest=prices[0]
        maxProfit=0
        for p in prices:
            lowest=min(lowest, p)
            maxProfit = max(maxProfit, p-lowest)

        return maxProfit
