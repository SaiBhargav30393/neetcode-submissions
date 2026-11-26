class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
       dct={}
       for i in range(0, len(nums)):
        if nums[i] in dct:
            return True
        dct[nums[i]]=1
       return False