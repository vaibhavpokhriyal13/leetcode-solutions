class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        maxP=0
        buyP=prices[0]
        n=len(prices)
        for i in range(1,n):
            if(prices[i]<buyP):
                buyP=prices[i]
            maxP=max(maxP,prices[i]-buyP)
        return maxP
        