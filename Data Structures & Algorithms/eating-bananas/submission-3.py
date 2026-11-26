class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        while l<r:
            k = (l+r)//2
            t=0
            for pile in piles:
                t+=math.ceil(pile/k)
            if t<=h:
                r=k
            else:
                l=k+1
        return r