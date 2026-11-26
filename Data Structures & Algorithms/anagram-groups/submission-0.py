class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dct={}
        for st in strs:
            counter=[0]*26
            for ch in st:
                counter[ord(ch)-ord('a')]+=1
            Key = tuple(counter)
            if Key in dct:
                dct[Key].append(st)
            else:
                dct[Key]=[st]
        return list(dct.values())
        