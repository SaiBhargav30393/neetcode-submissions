"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start,end =[],[]
        res,rooms,i,j=0,0,0,0
        for intr in intervals:
            start.append(intr.start)
            end.append(intr.end)
        start.sort()
        end.sort()
        while i<len(start):
            if start[i]<end[j]:
                i+=1
                res+=1
            else:
                j+=1
                res-=1
            rooms=max(rooms,res)
        return rooms