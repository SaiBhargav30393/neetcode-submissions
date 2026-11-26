class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        lp, rp= 1,1
        res=[]
        for i in range(len(nums)):
            res.append(lp)
            lp*=nums[i]
        for i in range(len(nums)-1,-1,-1):
            res[i]*=rp
            rp*=nums[i]
        return res
        