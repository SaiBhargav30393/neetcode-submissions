class Solution:
    def rob(self, nums: List[int]) -> int:
        def houseRobber(arr):
            one_back, two_back= 0,0
            for a in arr:
                current= max(a+two_back, one_back)
                two_back=one_back
                one_back=current
            return one_back
        return max(houseRobber(nums[1:]), houseRobber(nums[:-1])) if len(nums)>1 else nums[0]