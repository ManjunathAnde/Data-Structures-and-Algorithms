# Problem: 122. Best Time to Buy and Sell Stock II
# Date: 2026-12-27

# Approach: One pass, add every rise, reset the buying price each day
# Time: O(n)
# Space: O(1)

# Mental model:
# I'm selling stock, and if I get a lower price than yesterday, I note that and
# calculate profit (selling that day would be 0, so even if I do it, no impact).
# But I sell the next day, count the profit and finish my job. Then I hand over
# to another colleague, whose starting lowest price becomes today's price of stock.
#
# Whenever I get a lower number than the previous day's price, that becomes my
# buying price.
#
# What if 7,3,2, do we make negative profit at a point? No, lowestprice drops
# first, so profit that day is 0.

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        lowestprice=prices[0]
        profit=0
        for dayprice in prices:
            if dayprice<lowestprice:
                lowestprice=dayprice
            profit+=dayprice-lowestprice
            lowestprice=dayprice
        return profit