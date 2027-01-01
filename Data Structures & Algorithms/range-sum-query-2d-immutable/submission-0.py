class NumMatrix(object):

    def __init__(self, matrix):
        """
        :type matrix: List[List[int]]
        """
        self.matrix=matrix
        r,c = len(self.matrix), len(self.matrix[0])
        self.matrixSum= [[0 for _ in range(c)] for _ in range(r)]
        total=0
        for col in range(c):
            total+=matrix[0][col]
            self.matrixSum[0][col]=total
            
        for row in range(1,r):
            total=0
            for col in range(c):
                total+=self.matrix[row][col]
                self.matrixSum[row][col]=total+self.matrixSum[row-1][col]   

    def sumRegion(self, row1, col1, row2, col2):
        """
        :type row1: int
        :type col1: int
        :type row2: int
        :type col2: int
        :rtype: int
        """
        if not self.matrix or not self.matrix[0]:
            return 0
        result = self.matrixSum[row2][col2]
        
        if row1 > 0:
            result -= self.matrixSum[row1 - 1][col2]

        if col1 > 0:
            result -= self.matrixSum[row2][col1 - 1]

        if row1 > 0 and col1 > 0:
            result += self.matrixSum[row1 - 1][col1 - 1]

        return result   


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)