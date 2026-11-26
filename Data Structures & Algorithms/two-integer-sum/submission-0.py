class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dct={}
        for i in range(0,len(nums)):
            num2= target-nums[i]
            if num2 in dct:
                return [dct[num2],i]
            dct[nums[i]]=i