class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res=max(nums)
        maxProd, minProd = 1, 1
        for num in nums:
            temp=maxProd
            maxProd=max(maxProd*num, minProd*num, num)
            minProd=min(temp*num, minProd*num, num)
            res=max(res, maxProd)
        return res