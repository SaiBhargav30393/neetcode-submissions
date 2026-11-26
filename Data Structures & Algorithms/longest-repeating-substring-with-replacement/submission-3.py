class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l,res,dct =0,0,defaultdict(int)
        for i in range(len(s)):
            dct[s[i]]+=1
            while sum(dct.values())-max(dct.values())>k:
                dct[s[l]]-=1
                l+=1
                
            res=max(res, i-l+1)
        return res
