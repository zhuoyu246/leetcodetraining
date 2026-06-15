# 54. 螺旋矩阵 (Spiral Matrix)
# 核心思想：方向状态机（小机器人）。
# 设定右、下、左、上四个方向。机器人一直往前走，走到越界或者遇到打过标记的房间（已访问），
# 就原地右转（切换下一个方向）。Python 黑魔法是 zip(*matrix)[::-1]，但这里写标准的状态机。

class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        if not matrix: return []
        
        rows, cols = len(matrix), len(matrix[0])
        # 方向数组：右(0,1), 下(1,0), 左(0,-1), 上(-1,0)
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        d = 0  # 初始方向索引为 0（代表向右）
        
        r, c = 0, 0  # 机器人的初始坐标
        res = []
        
        # 矩阵里一共有 rows * cols 个数字，所以机器人刚好要走这么多次
        for _ in range(rows * cols):
            res.append(matrix[r][c])
            
            # 走到哪，就把这个房间涂黑（打上 '*' 标记），表示打扫过了
            matrix[r][c] = "*"
            
            # 试探性地往前迈一步
            next_r = r + dirs[d][0]
            next_c = c + dirs[d][1]
            
            # 撞墙判断：越界了，或者踩到了已经打扫过的房间（"*"）
            if not (0 <= next_r < rows and 0 <= next_c < cols and matrix[next_r][next_c] != "*"):
                # 必须“原地右转”（切换下一个方向）
                d = (d + 1) % 4  
                next_r = r + dirs[d][0]
                next_c = c + dirs[d][1]
                
            # 正式走到下一步
            r, c = next_r, next_c
            
        return res
