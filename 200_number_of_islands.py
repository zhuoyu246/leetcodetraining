# 200. 岛屿数量 (Number of Islands)
# 核心思想：BFS (广度优先搜索) 结合“病毒感染/打卡标记”。
# 双重 for 循环扫描全图，遇到 '1'（未发现的岛屿），岛屿数量 +1。
# 然后立马派直升机下去（触发 BFS），把这个岛所有相连的 '1' 都在 visit 集合里打上卡，
# 或者直接把原图上的 '1' 变成 '0'（沉岛策略），防止重复计数。

import collections

class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        if not grid:
            return 0

        rows, cols = len(grid), len(grid[0])
        visit = set()
        islands = 0

        def bfs(r, c):
            q = collections.deque()
            visit.add((r, c))
            q.append((r, c))

            while q:
                row, col = q.popleft()
                # 上下左右四个方向
                directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]

                for dr, dc in directions:
                    nr, nc = row + dr, col + dc
                    # 检查是否越界，是不是岛屿('1')，且还没被访问过
                    if (0 <= nr < rows and
                        0 <= nc < cols and
                        grid[nr][nc] == '1' and
                        (nr, nc) not in visit):
                        q.append((nr, nc))
                        visit.add((nr, nc))

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1' and (r, c) not in visit:
                    # 发现新岛屿，数量 +1
                    islands += 1
                    # 开始向四周扩散，把整座岛都标记为“已访问”
                    bfs(r, c)
                    
        return islands
