class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dct={}
        for i in range(len(nums)):
            comp= target-nums[i]
            if comp in dct:
                return [dct[comp],i]
            dct[nums[i]]=i
        