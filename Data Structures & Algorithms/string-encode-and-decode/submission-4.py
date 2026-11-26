class Solution:

    def encode(self, strs: List[str]) -> str:
        res=""
        for st in strs:
            res=res+str(len(st))+'#'+st
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        res=[]
        i, j=0, 0
        while j<len(s):
            if s[j]=='#':
                res.append(s[j+1:j+int(s[i:j])+1])
                j= j+int(s[i:j]) +1
                i=j
            j+=1
        return res

