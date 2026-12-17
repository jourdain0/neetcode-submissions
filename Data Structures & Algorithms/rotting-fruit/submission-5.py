class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # Similar to islands and treasure chest problem, but this
        # time we are tracking time and if fresh can reach 0
        ROWS, COLS = len(grid), len(grid[0])
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        q = deque()
        time = fresh = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    q.append([r, c])
        
        while q and fresh:
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in directions:
                    row, col = r + dr, c + dc
                    if (row < 0 or col < 0 or
                        row >= ROWS or col >= COLS or
                        grid[row][col] != 1):
                            continue
                    
                    grid[row][col] = 2
                    q.append([row, col])
                    fresh -= 1
            time += 1
        
        return time if not fresh else -1
                    