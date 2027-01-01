class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows,cols = len(matrix)-1, len(matrix[0])-1
        top, bottom = 0, rows

        while top<=bottom:
            m=(top+bottom)//2

            if target > matrix[m][-1]:
                top=m+1
            elif target< matrix[m][0]:
                bottom=m-1
            else:
                break
        
        if top>bottom:
            return False
        
        l,r = 0, cols
        while l<=r:
            mid=(l+r)//2

            if target > matrix[m][mid]:
                l=mid+1
            elif target < matrix[m][mid]:
                r=mid-1
            else:
                return True
        return False
        