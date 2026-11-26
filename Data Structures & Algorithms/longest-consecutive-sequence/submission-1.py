class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        res= 0
        for num in numsSet:
            ln=1
            if num-1 not in numsSet:
                while num+ln in numsSet:
                    ln+=1
                res=max(ln,res)
        return res
        