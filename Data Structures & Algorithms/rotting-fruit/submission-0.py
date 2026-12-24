class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        from collections import deque
        queue = deque()
        row, col = len(grid), len(grid[0])
        minutes = 0
        fresh = 0 
        for r in range(row):
            for c in range(col):
                if grid[r][c] == 2:
                    queue.append((r,c))
                if grid[r][c] == 1:
                    fresh += 1

        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        while queue and fresh > 0 :
            minutes += 1
            for _ in range(len(queue)):
                r,c = queue.popleft()
                for dr, dc in directions:
                    nr, nc = r+dr, c+dc  
                    if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        queue.append((nr,nc))
        return minutes if fresh == 0 else -1
