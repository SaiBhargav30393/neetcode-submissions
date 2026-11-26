class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        dct=defaultdict(int)
        l, res = 0, 0
        for ch in s:
            dct[ch]+=1
            while sum(dct.values())-max(dct.values())>k:
                dct[s[l]]-=1
                l+=1
            res=max(res,sum(dct.values()))
        return res