from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.dct=defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.dct[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        if key in self.dct and self.dct[key][0][0]<=timestamp:
            li = self.dct[key]
            l, r = 0, len(li)-1
            while l<r:
                m= (l+r+1)//2
                if li[m][0]>timestamp:
                    r=m-1
                else:
                    l=m
            return li[l][1]
        return ""
