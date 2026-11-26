class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t)>len(s):
            return ""
        countT, window = {}, {}
        for ch in t:
            countT[ch]= 1+countT.get(ch, 0)
        have, need = 0, len(countT)
        l, res, resLen =  0, "", float("inf")
        for r in range(len(s)):
            if s[r] in countT:
                window[s[r]]= 1 + window.get(s[r], 0)
                if window[s[r]] == countT[s[r]]:
                    have+=1
                while have== need:
                    if resLen>r-l+1:
                        res=s[l:r+1]
                        resLen= r-l+1
                    if s[l] in countT:
                        window[s[l]] -= 1
                        if window[s[l]]<countT[s[l]]:
                            have-=1
                    l+=1
        return res