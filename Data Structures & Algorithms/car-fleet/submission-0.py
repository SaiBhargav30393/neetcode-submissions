class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        v= []
        stk= []
        for i in range(len(position)):
            v.append([position[i], speed[i]])
        v.sort(reverse=True)
        for val in v:
            time=(target-val[0])/val[1]
            if stk:
                if stk[-1]<time:
                    stk.append(time)
            else:
                stk.append(time)
        return len(stk)
            