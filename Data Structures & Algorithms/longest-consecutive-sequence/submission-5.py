class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nms =set(nums)
        gl = 0
        for num in nums:
            lc=1
            if num-1 in nms:
                continue
            while num+1 in nms:
                lc+=1
                num+=1
            gl =max(lc,gl)
        return gl
        