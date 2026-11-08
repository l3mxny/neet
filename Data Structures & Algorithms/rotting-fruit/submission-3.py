class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #bfs
        q = deque()
        minutes = 0 
        fresh = 0 

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1:
                    fresh += 1
                if grid[row][col] == 2:
                    q.append((row,col))

        while q and fresh > 0:
            size = len(q)
            minutes += 1
            for _ in range(size):
                (row, col) = q.popleft()
                if row + 1 < len(grid) and grid[row+1][col] == 1:
                    q.append((row+1,col))
                    grid[row+1][col] = 2
                    fresh -= 1
                if row - 1 < len(grid) and grid[row-1][col] == 1:
                    q.append((row-1,col))
                    grid[row-1][col] = 2
                    fresh -= 1
                if col + 1 < len(grid[0]) and grid[row][col+1] == 1:
                    q.append((row,col+1))
                    grid[row][col+1] = 2
                    fresh -= 1
                if col - 1 >= 0 and grid[row][col-1] == 1:
                    q.append((row,col-1))
                    grid[row][col-1] = 2
                    fresh -= 1
        return minutes if fresh == 0 else -1
                    




        