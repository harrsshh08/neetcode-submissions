class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_mp = [set() for _ in range(9)]
        col_mp = [set() for _ in range(9)]
        box_mp = [set() for _ in range(9)]

        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue

                n = board[i][j]
                b = (i//3)*3 + (j//3)

                if n in row_mp[i] or n in col_mp[j] or n in box_mp[b]:
                    return False

                row_mp[i].add(n)
                col_mp[j].add(n)
                box_mp[b].add(n)
            
        return True
