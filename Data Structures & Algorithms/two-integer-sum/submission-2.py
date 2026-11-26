class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dct={}
        for i in range(0,len(nums)):
            key=target-nums[i]
            if key in dct:
                return [dct.get(key), i]
            dct[nums[i]]=i