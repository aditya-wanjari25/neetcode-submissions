class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
    
        rows, cols = len(grid), len(grid[0])
        visit = set()
        islands = 0
        
        def bfs(row, col):
            q = collections.deque()
            q.append((row, col))
            visit.add((row,col))

            while q:
                r, c = q.popleft()
                directions = [[-1,0], [1,0], [0,1], [0,-1]]

                for dr , dc in directions:
                    new_r , new_c = r + dr, c + dc

                    if (
                        new_r in range(rows)
                        and new_c in range(cols)
                        and grid[new_r][new_c] == "1"
                        and (new_r, new_c) not in visit
                    ):
                        q.append((new_r, new_c))
                        visit.add((new_r, new_c))



        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == "1" and (row, col) not in visit:
                    bfs(row,col)
                    islands += 1
        
        return islands

        