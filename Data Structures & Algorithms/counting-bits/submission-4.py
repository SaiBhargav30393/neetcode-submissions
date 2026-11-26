class Solution:
    def countBits(self, n: int) -> List[int]:
        res=[0]
        offset=1
        for i in range(1, n+1):
            res.append(1+res[i-offset])
            if i==offset:
                offset*=2
        return res

