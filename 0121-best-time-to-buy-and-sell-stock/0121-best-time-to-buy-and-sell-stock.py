class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minpro = float("inf")
        maxpro = 0
        for price in prices:
            if price < minpro:
                minpro = price
            elif price - minpro > maxpro:   
                maxpro = price - minpro
        return maxpro     