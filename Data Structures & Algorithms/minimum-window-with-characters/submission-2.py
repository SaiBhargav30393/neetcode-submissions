class Solution:
    def minWindow(self, s: str, t: str) -> str:
        countS, countT = defaultdict(int), defaultdict(int)
        l, res =0, ""
        if len(t)>len(s):
            return res
        for ch in t:
            countT[ch]+=1
        have, need = 0, len(countT)
        for i in range(len(s)):
            countS[s[i]]+=1
            if countT[s[i]]==countS[s[i]]:
                have+=1
            while have==need:
                if res=="" or len(res)>i-l+1:
                    res=s[l:i+1]
                countS[s[l]]-=1
                if countS[s[l]] < countT[s[l]]:
                    have -= 1
                l+=1
        return res
