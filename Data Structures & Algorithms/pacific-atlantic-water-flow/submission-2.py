class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific = set()
        atlantic = set()
        R, C= len(heights), len(heights[0])
        directions=[[1,0],[-1,0],[0,1],[0,-1]]
        res=[]
        def dfs(i,j,ocean,prevHeight):
            if i<0 or j<0 or i>=R or j>=C or (i,j) in ocean or heights[i][j]<prevHeight:
                return
            ocean.add((i,j))
            for dr,dc in directions:
                nr=i+dr
                nc=j+dc
                dfs(nr, nc, ocean, heights[i][j])

        for j in range(C):
            dfs(0,j,pacific,heights[0][j])
            dfs(R-1,j,atlantic,heights[R-1][j])
        for i in range(R):
            dfs(i,0,pacific,heights[i][0])
            dfs(i,C-1,atlantic,heights[i][C-1])
        for i in range(R):
            for j in range(C):
                if (i,j) in pacific and (i,j) in atlantic:
                    res.append([i,j])
        return res