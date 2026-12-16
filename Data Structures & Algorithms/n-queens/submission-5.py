class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # Keep 3 visit sets to know where we can place a queen on the board
        # If any of the sets return true while backtracking, then we know we
        # can't place a queen on that space.
        col, posDiag, negDiag = set(), set(), set()
        board = [["."] * n for r in range(n)]
        res = []

        def backtrack(r):
            if r == n:
                copy = ["".join(row) for row in board]
                res.append(copy)
                return
            
            for c in range(n):
                if c in col or (r + c) in posDiag or (r - c) in negDiag:
                    continue
                
                col.add(c)
                posDiag.add(r+c)
                negDiag.add(r-c)
                board[r][c] = "Q"
                backtrack(r+1)

                col.remove(c)
                posDiag.remove(r+c)
                negDiag.remove(r-c)
                board[r][c] = "."
                
        backtrack(0)
        return res