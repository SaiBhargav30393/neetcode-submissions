class Solution:
    def trap(self, height: List[int]) -> int:
        if len(height)<3:
            return 0
        lmax,rmax = height[0], height[-1]
        l,r = 0,len(height)-2
        res=0
        while l<=r:
            if lmax<rmax:
                if height[l]<lmax:
                    res+= lmax-height[l]
                lmax=max(lmax, height[l])
                l+=1
            else:
                if height[r]<rmax:
                    res+= rmax-height[r]
                rmax=max(rmax, height[r])
                r-=1
        return res
