class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x:x[0])
        res,endValue=0,intervals[0][1]
        for i in range(1,len(intervals)):
            if endValue>intervals[i][0]:
                res+=1
                endValue=min(endValue,intervals[i][1])
            else:
                endValue=max(endValue,intervals[i][1])
        return res
