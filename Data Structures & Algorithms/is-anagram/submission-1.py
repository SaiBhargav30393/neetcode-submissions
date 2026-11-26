class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dct = defaultdict(int)
        if len(s)!=len(t):
            return False
        for ch in s:
            dct[ch]+=1
        for ch in t:
            dct[ch]-=1
        for v in dct.values():
            if v!=0:
                return False
        return True