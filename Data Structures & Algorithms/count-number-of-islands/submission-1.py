from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        R, C = len(grid), len(grid[0])
        visited= set()
        directions= [(1,0),(-1,0),(0,1),(0,-1)]
        islands=0

        def dfs(r, c):
            if (r < 0 or c < 0 or r >= R or c >= C or grid[r][c] == "0" or (r,c) in visited):
                return
            visited.add((r,c))
            for dr, dc in directions:
                dfs(r + dr, c + dc)

        for i in range(R):
            for j in range(C):
                if (i,j) not in visited and grid[i][j]=="1":
                    dfs(i,j)
                    islands+=1
        return islands