class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dct1, dct2= defaultdict(int), defaultdict(int)
        if len(s)!= len(t):
            return False
        for i in range(0, len(s)):
            dct1[s[i]]+=1
            dct2[t[i]]+=1
        return dct1==dct2