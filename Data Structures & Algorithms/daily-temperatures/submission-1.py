class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res= [0]* len(temperatures)
        incStack = []
        for i, temp in enumerate(temperatures):
            while incStack and temperatures[incStack[-1]]<temp:
                idx = incStack.pop()
                res[idx]=i-idx
            incStack.append(i)
        return res