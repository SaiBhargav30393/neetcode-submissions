class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for x in range(9):
            row = set()
            col = set()

            for i in range(9):
                if board[i][x] != '.':
                    if board[i][x] in col:
                        return False
                    col.add(board[i][x])

            for j in range(9):
                if board[x][j] != '.':
                    if board[x][j] in row:
                        return False
                    row.add(board[x][j])
        
        def validateGrid(i, j):
            v = set()
            for r in range(i, i + 3):
                for c in range(j, j + 3):
                    if board[r][c] != '.':
                        if board[r][c] in v:
                            return False
                        v.add(board[r][c])
            return True

        for i in range(0, 9, 3):
            for j in range(0, 9 , 3):
                if not validateGrid(i,j):
                    return False
        return True

        