class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Use 3 dictionary, with hash sets as their values. One to keep
        # track of the rows, another to keep track of the columns, and
        # the last to keep track of the squares. If we encounter a number
        # that is already in its corresponding row, col, or square, then
        # the sudoku is invalid, otherwise it is valid

        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)

        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue
                if (board[r][c] in rows[r] or
                    board[r][c] in cols[c] or
                    board[r][c] in squares[(r // 3, c // 3)]):
                    return False
                rows[r].add(board[r][c])
                cols[c].add(board[r][c])
                squares[(r // 3, c // 3)].add(board[r][c])
        
        return True