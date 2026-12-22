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






        
