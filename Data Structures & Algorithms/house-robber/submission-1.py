class Solution:

    def rob(self, nums: List[int]) -> int:

        two_back, one_back =0, 0

        for n in nums:

            current= max(n+two_back, one_back)

            two_back=one_back

            one_back=current

        return current