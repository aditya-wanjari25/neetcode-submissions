class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def bfs(starts):
            visit = set(starts)          # seeds marked visited up front
            q = deque(starts)
            while q:
                r, c = q.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if (nr < 0 or nr == ROWS or nc < 0 or nc == COLS
                            or (nr, nc) in visit
                            or heights[nr][nc] < heights[r][c]):
                        continue
                    visit.add((nr, nc))
                    q.append((nr, nc))
            return visit

        pac_starts = [(0, c) for c in range(COLS)] + [(r, 0) for r in range(ROWS)]
        atl_starts = [(ROWS - 1, c) for c in range(COLS)] + [(r, COLS - 1) for r in range(ROWS)]

        pac, atl = bfs(pac_starts), bfs(atl_starts)
        return [[r, c] for r, c in pac & atl]