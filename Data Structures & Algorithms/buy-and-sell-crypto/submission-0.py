class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProftVal = 0;
        i = 0;

        while(i < len(prices)-1):
            sellingPrice = max(prices[i+1:]);
            profit = sellingPrice - prices[i];
            maxProftVal = max(maxProftVal, profit);
            i+=1;
        return maxProftVal;