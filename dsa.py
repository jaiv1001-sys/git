class Backtracking:
    # N-Queens
    def SolveNQueens(self, n): # n is n*n where it indicates the number of columns and rows aswell as number of queens
        board = [["."] * n for _ in range(n)] # creates the board
 
        cols = set() # stores the controlled columns
        diag1 = set() # stores the controlled diagonals
        diag2 = set() # stores the controlled anti diagonals

        result = [] # stores the results

        def backtrack(row):
            
            # if all the rows occupied valid solution
            if row == n: 
                result.append([" ".join(r) for r in board])
                return 
            
            # skips the occupied squares
            for col in range(n):
                if col in cols or (row - col) in diag1 or (row + col) in diag2:
                    continue 
                
                # inserts the occupied squares in sets
                board[row][col] = "Q"
                cols.add(col)
                diag1.add(row - col)
                diag2.add(row + col)  

                backtrack(row + 1) # move to next row using recursion

                # Backtracking undo to next valid solution
                board[row][col] = "."
                cols.remove(col)
                diag1.remove(row - col)
                diag2.remove(row + col) 

        backtrack(0)
        return result

bt = Backtracking()
solutions = bt.SolveNQueens(4)

for i, solution in enumerate(solutions, 1): # Board Representation
    print(f"Solution {i}: ")
    for row in solution:
        print(row)


# Valid Sudoku
from typing import List
from collections import defaultdict as dd

def ValidSudoku(board: List[List[str]]) -> bool:
    r = dd(set)
    c = dd(set)
    s = dd(set)

    for row in range(len(board)):
        for col in range(len(board)):
            if board[row][col] == ".":
                continue

    
            value = board[row][col]

            if value in r[row] or value in c[col] or value in s[row//3 and col//3]:
                return False
            
            r[row].add(value)
            c[col].add(value)
            s[row//3 and col//3].add(value)
    
    return True
# this is bracktracking valid Sudoku
# this is backtracking this is from feature branch