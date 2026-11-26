class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        goal= [[1 for j in range(n)] for i in range(m)]
        for i in range(m-2,-1,-1):
            for j in range(n-2,-1,-1):
                goal[i][j]=goal[i+1][j]+goal[i][j+1]
        return goal[0][0]