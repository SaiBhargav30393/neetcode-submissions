class MinStack:

    def __init__(self):
        self.stck=[]
        self.minstck = []
        
    def push(self, val: int) -> None:
        self.stck.append(val)
        if self.minstck and self.minstck[-1]<val:
            self.minstck.append(self.minstck[-1])
        else:
            self.minstck.append(val)
        

    def pop(self) -> None:
        self.minstck.pop()
        self.stck.pop()
        

    def top(self) -> int:
        return self.stck[-1]
        

    def getMin(self) -> int:
        return self.minstck[-1]
        
