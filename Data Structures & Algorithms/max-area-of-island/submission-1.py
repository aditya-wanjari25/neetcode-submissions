class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        if not grid:
            return 0
        
        visit = set()
        areas = list()

        rows, cols = len(grid), len(grid[0])

        def bfs(row,col):
            q = collections.deque()
            q.append((row, col))
            visit.add((row, col))

            directions = [[1,0], [-1,0],[0,-1],[0,1]]
            area = 1

            while q:
                r, c = q.popleft()
                
                for dr, dc in directions:
                    new_r , new_c = dr + r, dc + c
                    if (new_r in range(rows) and
                        new_c in range(cols) and
                        grid[new_r][new_c] == 1 and
                        (new_r,new_c) not in visit):
                        visit.add((new_r,new_c))
                        q.append((new_r,new_c))
                        area += 1
            
            areas.append(area)

            
        for r in range(rows):
            for c in range(cols):
                if (grid[r][c] == 1 and (r,c) not in visit):
                    bfs(r,c)
        
        return max(areas, default = 0)
                    

        