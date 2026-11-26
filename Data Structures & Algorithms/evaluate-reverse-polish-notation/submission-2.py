class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        res=[]
        chk = set("+-*/")
        for ch in tokens:
            if ch in chk:
                b=res.pop()
                a=res.pop()
                if ch=='+':
                    res.append(a+b)
                elif ch=='-':
                    res.append(a-b)
                elif ch=="*":
                    res.append(a * b)
                else:
                    res.append(int(a/b))
            else:
                res.append(int(ch))
        return res[0]