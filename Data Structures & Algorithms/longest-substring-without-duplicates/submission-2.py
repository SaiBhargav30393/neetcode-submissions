class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res,ln=set(), 0
        j=0
        for i in range(len(s)):
            while s[i] in res:
                res.remove(s[j])
                j+=1
            res.add(s[i])
            ln=max(ln,len(res))
        return ln