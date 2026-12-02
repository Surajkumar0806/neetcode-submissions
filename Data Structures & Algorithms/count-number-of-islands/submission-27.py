class Solution:
    #dfs
    def numIslands(self, grid: List[List[str]]) -> int:
        visit = set()
        island = 0
        directions = {
            (-1, 0),
            (1, 0),
            (0, -1),
            (0,1)
        }

        def dfs(row, col):
            visit.add((row, col))
            for dr, dc in directions:
                new_row = row + dr
                new_col = col + dc

                if (0<= new_row < len(grid) and 0 <= new_col < len(grid[0])):
                    if (new_row, new_col) not in visit:
                        if grid[new_row][new_col] == "1":
                            dfs(new_row, new_col)
        
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == "1" and (row, col) not in visit:
                    island+=1
                    dfs(row, col)
        return island