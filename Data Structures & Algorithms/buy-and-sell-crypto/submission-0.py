class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mn, res = 1000, 0
        for i in range(len(prices)):
            if prices[i]<mn:
                mn=prices[i]
            else:
                res=max(prices[i]-mn, res)
        return res
                
        