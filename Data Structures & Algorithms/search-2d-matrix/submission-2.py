class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        st = 0
        en = len(matrix) - 1
        row = -1
        while st <= en:
            mid = (st + en)//2
            if matrix[mid][0] > target:
                en = mid - 1
            elif matrix[mid][-1] < target:
                st = mid + 1
            else:
                row = mid
                break
        if row == -1:
            return False
        
        l = 0
        r = len(matrix[row]) - 1

        while l <= r:
            m = (l + r)//2

            if matrix[row][m] == target:
                return True
            elif matrix[row][m] < target:
                l = m + 1
            else:
                r = m - 1

        return False