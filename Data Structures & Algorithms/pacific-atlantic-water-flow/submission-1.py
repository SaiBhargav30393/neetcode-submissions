class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific = set()
        atlantic = set()
        R, C= len(heights), len(heights[0])
        directions=[[1,0],[-1,0],[0,1],[0,-1]]
        #pacific
        for j in range(C):
            pacific.add((0,j))
        for i in range(R):
            pacific.add((i,0))
        #atlantic
        for j in range(C): 
            atlantic.add((R-1,j))
        for i in range(R):
            atlantic.add((i,C-1))
        def searchOcean(i,j,ocean,visited):
            if (i,j) in ocean:
                return True
            visited.add((i,j))
            for dr,dc in directions:
                nr=i+dr
                nc=j+dc
                if nr<0 or nc<0 or nr>=R or nc>=C or (nr,nc) in visited:
                    continue
                if heights[nr][nc]<=heights[i][j]:
                    if searchOcean(nr,nc,ocean,visited):
                        return True
            return False

        for i in range(R):
            for j in range(C):
                if searchOcean(i,j,pacific,set()):
                    pacific.add((i,j))
                if searchOcean(i,j,atlantic,set()):
                    atlantic.add((i,j))
        return [[r, c] for r, c in pacific & atlantic]
