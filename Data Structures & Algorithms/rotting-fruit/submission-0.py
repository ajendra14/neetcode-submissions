class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        q = deque()
        fresh=0
        time=0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==2:
                    q.append([r,c])
                elif grid[r][c]==1:
                    fresh+=1
        
        def addCell(r,c):
            nonlocal fresh

            if r<0 or c<0 or r>=rows or c>=cols or grid[r][c]!=1:
                return 
            
            fresh-=1
            q.append([r,c])
            grid[r][c]=2

        while q and fresh:

            for _ in range(len(q)):
                r,c = q.popleft()
                addCell(r+1,c)
                addCell(r-1,c)
                addCell(r,c+1)    
                addCell(r,c-1)
            time+=1

        return time if fresh==0 else -1










