class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        l_max, g_max = nums[0], nums[0]
        for i in range(1,len(nums)):
            l_max= max(nums[i], nums[i]+l_max)
            g_max=max(l_max,g_max)
        return g_max