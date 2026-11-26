class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dct=defaultdict(list)
        for s in strs:
            occ = [0]* 26
            for ch in s:
                occ[ord(ch)-ord('a')]+=1
            dct[tuple(occ)].append(s)
        return list(dct.values())