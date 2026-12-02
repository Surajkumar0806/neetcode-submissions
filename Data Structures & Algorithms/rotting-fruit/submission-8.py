class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        directions = [
                        (-1,0),
                        (1,0),
                        (0,-1),
                        (0,1)
                    ]
        minute = 0
        count = 0
        q = deque([])

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] != 0:
                    if grid[row][col] == 1:
                        count+=1
                    if grid[row][col] == 2:
                        q.append((row, col))
        
        while q and count > 0:
            level_size = len(q)
            for _ in range(level_size):
                row, col = q.popleft()
                for dr, dc in directions:
                    new_row = row + dr
                    new_col = col + dc
                    if (new_row >= 0 and new_col >= 0 
                        and new_row < len(grid) 
                        and new_col < len(grid[0]) 
                        and grid[new_row][new_col] == 1):
                        grid[new_row][new_col] = 2
                        q.append((new_row, new_col))
                        count-=1
            minute+=1
        return minute if count == 0 else -1
                    