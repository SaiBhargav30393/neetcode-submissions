class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        dct, j, res = defaultdict(int), 0, 0
        for ch in s:
            dct[ch]= 1 + dct.get(ch, 0)
            while sum(dct.values())- max(dct.values())>k:
                dct[s[j]]-=1
                j+=1
            res=max(res, sum(dct.values()))
        return res
        