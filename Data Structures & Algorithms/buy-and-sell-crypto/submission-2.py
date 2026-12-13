class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProftVal = 0;
        i = 1;
        lowestBuyPrice = prices[0];
        while(i < len(prices)):
            profit = prices[i] - lowestBuyPrice;
            maxProftVal = max(maxProftVal, profit);
            lowestBuyPrice = min(prices[i], lowestBuyPrice)
            i+=1;
        return maxProftVal;