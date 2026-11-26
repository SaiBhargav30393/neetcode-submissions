class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        timeList = []
        stck = []
        for i in range(len(position)):
            timeList.append([position[i],speed[i]])
        timeList.sort()
        for i in range(len(timeList)-1,-1,-1):
            p ,s = timeList[i]
            timeReq = (target-p)/s
            if stck and stck[-1]>=timeReq:
                continue
            stck.append(timeReq)
        return len(stck)

        