# 94. 二叉树的中序遍历 (Binary Tree Inorder Traversal)
# 核心思想：树天生适合递归。口诀：左 -> 根 -> 右。
# 定义一个专门跑腿的辅助函数 dfs，省去传递结果数组的麻烦。

from typing import Optional, List

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # 准备结果数组
        res = []
        
        # 定义专门用来递归跑腿的辅助函数
        def dfs(node):
            # 终止条件：如果是空地，赶紧原路返回
            if not node:
                return
            
            # 中序遍历的核心口诀：左 -> 根 -> 右
            dfs(node.left)        # 探查左边
            res.append(node.val)  # 把中间的根节点装进口袋
            dfs(node.right)       # 探查右边
            
        # 传达命令：从大树的根部出发
        dfs(root)
        
        return res
