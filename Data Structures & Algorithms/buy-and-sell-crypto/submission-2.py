class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mn,res = float("inf"), 0
        for price in prices:
            mn=min(price, mn)
            res=max(res,price-mn)
        return res