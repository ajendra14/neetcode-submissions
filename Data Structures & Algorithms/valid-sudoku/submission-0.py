class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowMap = collections.defaultdict(set)
        colMap = collections.defaultdict(set)
        squareMap = collections.defaultdict(set)

        rows,cols = len(board), len(board[0])
        for r in range(rows):
            for c in range(cols):
                if board[r][c]=='.':
                    continue 
                if (board[r][c] in rowMap[r] or board[r][c] in colMap[c] or board[r][c] in squareMap[(r//3,c//3)]):
                    return False
                
                rowMap[r].add(board[r][c])
                colMap[c].add(board[r][c])
                squareMap[(r//3,c//3)].add(board[r][c])
        
        return True  