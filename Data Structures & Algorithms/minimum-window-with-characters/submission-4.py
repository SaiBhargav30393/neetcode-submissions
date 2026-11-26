class Solution:
    def minWindow(self, s: str, t: str) -> str:
        dctS, dctT = defaultdict(int), defaultdict(int)
        l = 0
        res = ""
        for ch in t:
            dctT[ch] += 1
        freqS, freqT = 0, len(dctT)
        for r in range(len(s)):
            dctS[s[r]] += 1
            if s[r] in dctT and dctT[s[r]] == dctS[s[r]]:
                freqS += 1
            while freqS == freqT:
                if res == "" or len(res) > r - l + 1:
                    res = s[l:r+1]
                if s[l] in dctT and dctT[s[l]] == dctS[s[l]]:
                    freqS -= 1
                dctS[s[l]] -= 1
                l += 1
        return res