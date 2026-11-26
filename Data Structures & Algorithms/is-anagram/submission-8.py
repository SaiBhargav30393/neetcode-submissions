class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        dctS, dctT = {},{}
        for i in range(len(s)):
            dctS[s[i]]=1+dctS.get(s[i],0)
            dctT[t[i]]=1+dctT.get(t[i],0)
        return dctS==dctT