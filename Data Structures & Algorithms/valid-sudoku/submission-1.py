class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check row
        # board[i][j] run on i
        for i in range(9):
            row_counter = set()
            for j in range(9):
                cell = board[i][j]
                if cell == ".":
                    continue
                if cell in row_counter:
                    return False
                row_counter.add(cell)
        
        # check column
        # board[i][j] run on j
        for i in range(9):
            column_counter = set()
            for j in range(9):
                cell = board[j][i]
                if cell == ".":
                    continue
                if cell in column_counter:
                    return False
                column_counter.add(cell)
        
        # check cells
        # board[i][j] take 0, 1, 2 offset for both

        for di in range(0,9,3):
            for dj in range(0,9,3):
                square_counter = set()
                for i in range(3):
                    for j in range(3):
                        cell = board[i + di][j + dj]
                        if cell == ".":
                            continue
                        if cell in square_counter:
                            return False
                        square_counter.add(cell)

        return True