class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row,col = len(matrix) -1, len(matrix
        [0]) -1
        l,r = [0,0],[row,col]

        while (l[0] *len(matrix
        [0]) + l[1]) <= (r[0] *len(matrix
        [0]) + r[1]):
            total = (l[0]*len(matrix
        [0]) + l[1] + r[0]*len(matrix
        [0]) + r[1]) // 2
           
            mid = [total // len(matrix
        [0]), total % len(matrix
        [0])]
           

            if matrix[mid[0]][mid[1]] > target:
                if mid[1] == 0:
                    r = [mid[0]-1,col]
                else:
                    r = [mid[0],mid[1]-1]
            elif matrix[mid[0]][mid[1]] < target:
                if mid[1] == col:
                    l =[mid[0]+1,0]
                else:
                    l =[mid[0],mid[1]+1]
            else:
                return True

        return False