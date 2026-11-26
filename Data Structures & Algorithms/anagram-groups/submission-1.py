class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
       dct=defaultdict(list)
       for st in strs:
        counter=[0]*26
        for i in range(0, len(st)):
            counter[ord(st[i])-ord("a")]+=1
        dct[tuple(counter)].append(st)
       return list(dct.values())

        