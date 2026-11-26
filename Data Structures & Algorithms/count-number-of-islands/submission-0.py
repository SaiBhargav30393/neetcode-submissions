from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        R, C = len(grid), len(grid[0])
        visited= set()
        directions= [(1,0),(-1,0),(0,1),(0,-1)]
        islands=0
        def bfs(i,j):
            qu = deque([[i,j]])
            visited.add((i,j))
            while qu:
                r,c=qu.popleft()
                for dr,dc in directions:
                    if (r+dr) in range(R) and (c+dc) in range(C) and grid[r+dr][c+dc]=="1" and (r+dr, c+dc) not in visited:
                        visited.add((r+dr, c+dc))
                        qu.append([r+dr, c+dc])

        for i in range(R):
            for j in range(C):
                if (i,j) not in visited and grid[i][j]=="1":
                    bfs(i,j)
                    islands+=1
        return islands