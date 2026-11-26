class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stck = []
        for ch in tokens:
            if ch=='+':
                val1=int(stck.pop())
                val2=int(stck.pop())
                stck.append(val1+val2)
            elif ch=='-':
                val1=int(stck.pop())
                val2=int(stck.pop())
                stck.append(val2-val1)
            elif ch=='*':
                val1=int(stck.pop())
                val2=int(stck.pop())
                stck.append(val1*val2)
            elif ch=='/':
                val1=int(stck.pop())
                val2=int(stck.pop())
                stck.append(val2/val1)
            else:
                stck.append(ch)
        return int(stck[0])
