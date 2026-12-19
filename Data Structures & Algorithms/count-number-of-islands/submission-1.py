class Solution:
    def traverseIsland(self, row, col, grid):
        if row < 0 or col < 0 or row >= len(grid) or col >= len(grid[0]) or grid[row][col] == '-1' or grid[row][col] == '0':
            return
        
        grid[row][col] = '-1'
        self.traverseIsland(row+1, col, grid)
        self.traverseIsland(row-1, col, grid)
        self.traverseIsland(row, col+1, grid)
        self.traverseIsland(row, col-1, grid)
    
    def numIslands(self, grid: List[List[str]]) -> int:
        n = len(grid)
        m = len(grid[0])
        total_islands = 0

        for i in range(0,n):
            for j in range(0,m):
                if grid[i][j] == '1':
                    total_islands += 1
                    self.traverseIsland(i,j,grid)
                    # print(grid)
                
        
        return total_islands