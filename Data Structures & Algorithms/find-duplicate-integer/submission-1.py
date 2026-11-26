class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slw, fst = 0 , 0
        while True:
            slw = nums[slw]
            fst = nums[nums[fst]]
            if slw==fst:
                break
        slw1 = 0
        while slw!=slw1:
            slw=nums[slw]
            slw1=nums[slw1]
        return slw
