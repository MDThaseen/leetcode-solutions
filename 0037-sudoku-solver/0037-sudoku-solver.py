class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        empty = []

        # 1. Pre-populate sets and collect empty cells
        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == '.':
                    empty.append((r, c))
                else:
                    rows[r].add(val)
                    cols[c].add(val)
                    boxes[(r // 3) * 3 + (c // 3)].add(val)

        # 2. Backtrack only over the empty cells list
        def backtrack(idx: int) -> bool:
            if idx == len(empty):
                return True

            r, c = empty[idx]
            box_idx = (r // 3) * 3 + (c // 3)

            for num in "123456789":
                if num not in rows[r] and num not in cols[c] and num not in boxes[box_idx]:
                    # Place
                    board[r][c] = num
                    rows[r].add(num)
                    cols[c].add(num)
                    boxes[box_idx].add(num)

                    if backtrack(idx + 1):
                        return True

                    # Backtrack
                    board[r][c] = '.'
                    rows[r].remove(num)
                    cols[c].remove(num)
                    boxes[box_idx].remove(num)

            return False

        backtrack(0)


# class Solution:
#     def solveSudoku(self, board: list[list[str]]) -> None:
#         """
#         Do not return anything, modify board in-place instead.
#         """
#         self.solve(board)  # sub function
    
#     def solve(self, board):
#         for r in range(9):
#             for c in range(9):
#                 if board[r][c] == '.':
#                     for num in range(1,10):
#                         num_char = str(num)
#                         if self.isValid(board,r,c,num_char):
#                             board[r][c] = num_char
#                             if self.solve(board):
#                                 return True
#                             else:
#                                 board[r][c] = '.' #backtracn
#                     return False
#         return True
#     def isValid(self, board, row, col, num_char):
#         box_row_start = (row // 3) * 3
#         box_col_start = (col // 3) * 3

#         for i in range(9):
#             if board[row][i] == num_char:  # check row
#                 return False
#             if board[i][col] == num_char:  # check col
#                 return False
#             # time to check the 3*3 grid
#             r_box = box_row_start + i //3
#             c_box = box_col_start + i % 3
            
#             if board[r_box][c_box] == num_char:
#                 return False
#         return True