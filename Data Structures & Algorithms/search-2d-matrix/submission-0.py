class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        t, b = 0, len(matrix)-1
        l, r = 0, len(matrix[0])-1
        ROW = -1
        while t<=b:
            m= (t+b)//2
            if matrix[m][0]<=target<=matrix[m][r]:
                ROW=m
                break
            elif target>matrix[m][r]:
                t=m+1
            else:
                b=m-1
        if ROW==-1:
            return False
        while l<=r:
            m = (l+r)//2
            if matrix[ROW][m]==target:
                return True
            elif target>matrix[ROW][m]:
                l=m+1
            else:
                r=m-1
        return False