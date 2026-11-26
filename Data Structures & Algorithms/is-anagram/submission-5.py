class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counter= [0]* 26
        if len(s)!=len(t):
            return False
        for i in range(0, len(s)):
            counter[ord(s[i])-ord('a')]+=1
            counter[ord(t[i])-ord('a')]-=1
        for c in counter:
            if c!=0:
                return False
        return True