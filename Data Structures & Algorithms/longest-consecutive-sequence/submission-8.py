class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        st=set(nums)
        res=1
        for n in nums:
            l=1
            if n-1 in st:
                continue
            while n+l in st:
                l+=1
            res=max(res,l)
        return res