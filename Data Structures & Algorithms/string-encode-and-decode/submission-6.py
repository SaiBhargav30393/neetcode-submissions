class Solution:

    def encode(self, strs: List[str]) -> str:
        res= ''
        for st in strs:
            res+= str(len(st))+'#'+st
        return res

    def decode(self, s: str) -> List[str]:
        res=[]
        r=0
        while r<len(s):
            l=r
            while s[r]!='#':
                r+=1
            ln = int(s[l:r])
            res.append(s[r+1:r+ln+1])
            r = r+ln+1
        return res