class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        sr, res, j = set(), 0, 0
        for ch in s:
            while ch in sr:
                sr.remove(s[j])
                j+=1
            sr.add(ch)
            res=max(res, len(sr))
        return res