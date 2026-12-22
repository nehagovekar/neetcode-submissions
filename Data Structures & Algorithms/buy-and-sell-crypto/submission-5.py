class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy=0
        sell=buy+1
        max_profit=0

        for sell in range(len(prices)):
            if(prices[sell]<prices[buy]):
                buy=sell
            else:
                diff=prices[sell]-prices[buy]
                max_profit= max(max_profit, diff)

        return max_profit

'''
Notes:
1. Try not to complicate it, you understood that buy should always be less than sell. If sell is a smaller number it makes sense to allocate it to buy because we want the smallest number for buy
2.For loop is sell because we adjust buy as the lowest but we want to traverse all the prices to get the best max and check for the difference and return the max.
'''





        
