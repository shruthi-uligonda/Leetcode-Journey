# Lucky Number in Matrix

class Solution:
    def luckyNumbers(self, matrix: list[list[int]]) -> list[int]:
        '''row_mins = {min(row) for row in matrix}
        col_maxs = {max(col) for col in zip(*matrix)}
        return list(row_mins & col_maxs)'''

        rows = len(matrix)
        cols = len(matrix[0])

        row_min = []
        for r in range(rows):
            current_min = matrix[r][0]
            for c in range(1, cols):
                if matrix[r][c] < current_min:
                    current_min = matrix[r][c]
            row_min.append(current_min)

        col_max = []
        for c in range(cols):
            current_max = matrix[0][c]
            for r in range(1, rows):
                if matrix[r][c] > current_max:
                    current_max = matrix[r][c]
            col_max.append(current_max)

        ans = []
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == row_min[r] and matrix[r][c] == col_max[c]:
                    ans.append(matrix[r][c])
        return ans
