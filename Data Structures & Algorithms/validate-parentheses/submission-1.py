class Solution:
    def isValid(self, s: str) -> bool:
        dct= {')':'(', ']':'[','}':'{'}
        li= []
        for ch in s:
            if ch in dct:
                if not li or li.pop()!= dct[ch]:
                    return False
            else:
                li.append(ch)
        return True if len(li)==0 else False

        