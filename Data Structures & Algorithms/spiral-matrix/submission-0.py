class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res=[]
        L, R = 0 ,len(matrix[0])
        T, B = 0 ,len(matrix)
        while L<R and T<B:
            for j in range(L,R):
                res.append(matrix[T][j]) 
            T+=1
            for i in range(T,B):
                res.append(matrix[i][R-1])
            R-=1
            if L>=R or T>=B:
                break
            for j in range(R-1,L-1,-1):
                res.append(matrix[B-1][j])
            B-=1
            for i in range(B-1,T-1,-1):
                res.append(matrix[i][L])
            L+=1
        return res