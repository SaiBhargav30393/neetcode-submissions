class Solution:
    def isValid(self, s: str) -> bool:
        dct = {']':'[', '}':'{', ')':'('}
        stck= []
        for ch in s:
            if ch in dct and stck:
                if dct[ch]!=stck.pop():
                    return False
            else:
                stck.append(ch)
        print(stck)
        return True if len(stck)==0 else False 