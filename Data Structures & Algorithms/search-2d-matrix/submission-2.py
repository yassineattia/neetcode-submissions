class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rowNumber = self.verticalBS(matrix, target)
        if rowNumber == -1:
            return False
        return self.horizentalBS(matrix[rowNumber], target)
        
    def verticalBS(self, matrix, target):
        bottom = 0
        top = len(matrix) - 1
        while(top >= bottom):
            mid = bottom + (top - bottom) // 2
            if target >= matrix[mid][0] and target <= matrix[mid][len(matrix[0]) - 1]:
                return mid
            if matrix[mid][0] > target:
                top = mid - 1
            else:
                bottom = mid + 1
        
        return -1

    def horizentalBS(self, row, target):
        start = 0
        end = len(row) - 1
        while(end >= start):
            mid = start + (end - start) // 2
            if row[mid] == target:
                return True
            if row[mid] < target:
                start = mid + 1
            else:
                end = mid - 1
        return False