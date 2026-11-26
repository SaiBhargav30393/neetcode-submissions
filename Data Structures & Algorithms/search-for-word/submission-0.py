class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        R, C = len(board), len(board[0])
        path=set()
        def dfs(i,j,k):
            if k==len(word):
                return True
            elif i<0 or j<0 or i>=R or j>=C or (i,j) in path or word[k]!=board[i][j]:
                return False
            path.add((i,j))
            res= dfs(i+1,j,k+1) or dfs(i-1,j,k+1) or dfs(i,j+1,k+1) or dfs(i,j-1,k+1)
            path.remove((i,j))
            return res
        for i in range(R):
            for j in range(C):
                if dfs(i,j,0): 
                    return True
        return False
        