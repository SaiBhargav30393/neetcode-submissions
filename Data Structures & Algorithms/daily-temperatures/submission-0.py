class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res= [0] * len(temperatures)
        stk=[]
        for r in range(len(temperatures)):
            while stk and temperatures[stk[-1]]<temperatures[r]:
                idx=stk.pop()
                res[idx]= r-idx
            stk.append(r)
        return res