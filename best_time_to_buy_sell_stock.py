# Problem: Best Time to Buy and Sell Stock
# Date: 20 Sep 2026

# Approach: Single pass with running state. Track the minimum stock price seen so far
# as we move through the array. At every day, calculate the profit if we sold today
# (current price minus min price so far). Update max profit if this beats the best seen.
# One pass, two variables, no nested loops.

# Time: O(n) - single pass through the prices array
# Space: O(1) - only two variables regardless of input size

# Mental model: 
# Part 1 - Buying: I'm looking for the store that sells me a pizza for the cheapest 
# possible rate. Every time I discover a new store cheaper than my current best, I note 
# that store down. That noted store is my min_stock_price.
# Part 2 - Selling: After noting the cheapest store so far, I check how much profit I'd 
# make if I sold the pizza today at the current price. If that profit beats my best deal 
# so far, I update my best deal. By the end I know the maximum profit possible.

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_stock_price=prices[0] #start min_stick_price with first element in list
        max_profit=0
        for price in prices[1:]: #start from second elemnt in list
            if price<min_stock_price: #if stock on a day is coming for a cheaper price, buy it  
                min_stock_price=price 
            current_profit= price-min_stock_price #count profit if i sell today 
            #The cheapest stock price will always remain the smallest one and gets updated if next day price is lesser
            if current_profit> max_profit: #if the profit i am making is bigger then the profit i would have made from a previous transaction,
                max_profit=current_profit #put the present profit as max profit, which is my best deal
        return max_profit