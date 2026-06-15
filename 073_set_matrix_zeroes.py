# 73. 矩阵置零 (Set Matrix Zeroes)
# 核心思想：把第一行和第一列当成“公共黑板（记事本）”。
# 遇到 0，就在第一行和第一列对应的位置打个叉。
# 难点在于 matrix[0][0] 会被行和列共用，所以需要额外的一个变量来记录第一列到底有没有 0。

class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        rows, cols = len(matrix), len(matrix[0])
        
        # 用来记录第一列本来有没有 0
        first_col_has_zero = False
        
        # 1. 扫描整个矩阵，把 0 的信息登记到“黑板”（第一行和第一列）上
        for r in range(rows):
            # 检查第一列是否有 0
            if matrix[r][0] == 0:
                first_col_has_zero = True
                
            # 检查其它列
            for c in range(1, cols):
                if matrix[r][c] == 0:
                    matrix[r][0] = 0  # 在行首打个标记
                    matrix[0][c] = 0  # 在列首打个标记
                    
        # 2. 根据黑板上的标记，把内部的房间置零（注意：必须避开第一行和第一列先！）
        for r in range(1, rows):
            for c in range(1, cols):
                if matrix[r][0] == 0 or matrix[0][c] == 0:
                    matrix[r][c] = 0
                    
        # 3. 处理第一行（看看 matrix[0][0] 有没有被刚才登记内部 0 的时候牵连变成 0）
        if matrix[0][0] == 0:
            for c in range(cols):
                matrix[0][c] = 0
                
        # 4. 最后处理第一列（用我们一开始存好的额外变量）
        if first_col_has_zero:
            for r in range(rows):
                matrix[r][0] = 0
