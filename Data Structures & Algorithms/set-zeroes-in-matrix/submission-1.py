class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        firstRowZero, firstColZero = False, False
        R, C = len(matrix), len(matrix[0])
        for j in range(C):
            if matrix[0][j]==0:
                firstRowZero=True
        for i in range(R):
            if matrix[i][0]==0:
                firstColZero=True
        for i in range(1,R):
            for j in range(1,C):
                if matrix[i][j]==0:
                    matrix[i][0]=0
                    matrix[0][j]=0
        for i in range(1,R):
            for j in range(1,C):
                if matrix[i][0]==0 or matrix[0][j]==0:
                    matrix[i][j]=0
        if firstRowZero:
            for j in range(C):
                matrix[0][j]=0
        if firstColZero:
            for i in range(R):
                matrix[i][0]=0    