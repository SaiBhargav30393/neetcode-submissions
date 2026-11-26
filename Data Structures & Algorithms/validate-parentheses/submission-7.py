class Solution:
    def isValid(self, s: str) -> bool:
        dct={']':'[','}':'{',')':'('}
        qu=[]
        for ch in s:
            if qu and ch in dct:
                if qu.pop()!=dct[ch]:
                    return False
            else:
                qu.append(ch)
        return True if len(qu)==0 else False