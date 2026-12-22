class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ROWS = 9
        COLS = 9
        #separate between different sections
        rows = collections.defaultdict(set)
        cols = collections.defaultdict(set)
        squares = collections.defaultdict(set)

        for r in range(ROWS):
            for c in range(COLS):
                pos = board[r][c]

                if pos == ".":
                    continue

                if pos in rows[r] or pos in cols[c] or pos in squares[(r//3,c//3)]:
                    return False
                
                else:
                    rows[r].add(pos)
                    cols[c].add(pos)
                    squares[(r//3, c//3)].add(pos)
        
        return True

