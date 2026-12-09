class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """







        max_profit = 0
        min_price = float('inf')
        for i in range(len(prices)):
            min_price = min(prices[i],min_price)
            max_profit = max(max_profit, prices[i]-min_price)
        return max_profit

