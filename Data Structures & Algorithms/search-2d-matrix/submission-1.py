class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i in range(len(matrix)):
            if target <= matrix[i][-1]:
                st = 0
                en = len(matrix[i]) - 1

                while st <= en:
                    mid = (st + en)//2
                    if matrix[i][mid] == target:
                        return True
                    elif matrix[i][mid] > target:
                        en = mid - 1
                    else:
                        st = mid + 1
                
        return False