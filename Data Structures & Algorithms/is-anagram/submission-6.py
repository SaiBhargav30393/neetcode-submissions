class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        rm1, rm2 = {},{}
        if len(s)!= len(t):
            return False
        for i in range(len(s)):
            rm1[s[i]]=1+rm1.get(s[i],0)
            rm2[t[i]]=1+rm2.get(t[i],0)
        return rm1== rm2
        