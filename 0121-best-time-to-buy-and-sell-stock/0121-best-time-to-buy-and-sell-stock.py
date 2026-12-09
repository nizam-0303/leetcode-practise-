class Solution(object):
    def maxProfit(self, p):
        profit = 0
        lowest_price = float("inf")

        for price in p:
            if price < lowest_price:
                lowest_price = price
            else:
                profit = max(profit, price - lowest_price)

        return profit