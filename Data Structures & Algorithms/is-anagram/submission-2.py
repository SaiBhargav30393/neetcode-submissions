class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counter= [0]*26
        for ch in s:
            counter[ord(ch)-ord('a')]+=1
        for ch in t:
            counter[ord(ch)-ord('a')]-=1
        return all(x == 0 for x in counter)