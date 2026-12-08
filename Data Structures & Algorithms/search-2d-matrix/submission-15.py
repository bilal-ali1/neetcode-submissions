class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Binary search on rows, then once you identify the proper row, 
        # binary search on that row.

        top, bottom = 0, len(matrix) - 1

        # Row is valid if lowestElement <= target <= highest element
        while top <= bottom:
            middle = (top + bottom) // 2 
            if matrix[middle][0] > target: # search row is too low 
                bottom = middle - 1
            elif matrix[middle][-1] < target: # search row is too high
                top = middle + 1
            else: # search row is perfect
                left, right = 0, len(matrix[middle]) - 1
                while left <= right:
                    search = (left + right) // 2
                    if matrix[middle][search] > target:
                        right = search - 1
                    elif matrix[middle][search] < target:
                        left = search + 1
                    else:
                        return True
                print("here")
                return False
        print("there")
        return False
                 