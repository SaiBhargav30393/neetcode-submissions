class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dct1, dct2= {},{}
        if len(s)!= len(t):
            return False
        for i in range(0, len(s)):
            dct1[s[i]]=1+dct1.get(s[i], 0)
            dct2[t[i]]=1+dct2.get(t[i], 0)
        return dct1==dct2