class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = collections.defaultdict(set)
        cols = collections.defaultdict(set)
        three_squares = collections.defaultdict(set)

        for r in range(9): #9 is fixed -> iterate rows
            for c in range(9): #iterate cols
                if board[r][c] == '.':
                    continue
                if(
                    board[r][c] in rows[r] or
                    board[r][c] in cols[c] or
                    board[r][c] in three_squares[r//3, c//3]
                ):
                    return False
                rows[r].add(board[r][c])
                cols[c].add(board[r][c])
                three_squares[r//3, c//3].add(board[r][c])
        return True

        