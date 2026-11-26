class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        st,res= set(nums),0
        for num in nums:
            i=1
            if num-1 not in st:
                while num+i in st:
                    i+=1
                res= max(res, i)
        return res