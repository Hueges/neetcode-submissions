import numpy as np
from collections import defaultdict
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        numerical_board = [[int(polje) if polje != "." else 0 for polje in red] for red in board]
        sudoku_matrica = np.array(numerical_board, dtype=int)
        
        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)

        for r in range(9):
            for c in range(9):
                val = sudoku_matrica[r][c]

                if val == 0:
                    continue
                
                sq_index = (r // 3) * 3 + (c // 3)

                if (val in rows[r] or
                    val in cols[c] or
                    val in squares[sq_index]):
                    return False
                
                rows[r].add(val)
                cols[c].add(val)
                squares[sq_index].add(val)
        return True
