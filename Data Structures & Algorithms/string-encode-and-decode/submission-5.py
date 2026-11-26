class Solution:

    def encode(self, strs: List[str]) -> str:
        res=""
        for st in strs:
            res=res+str(len(st))+'#'+st
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        res=[]
        i=0
        while i<len(s):
            j=i
            while s[j]!='#':
                j+=1
            ln= int(s[i:j])
            res.append(s[j+1:j+ln+1])
            i=j+ln+1
        return res

