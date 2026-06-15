# 226. 翻转二叉树 (Invert Binary Tree)
# 核心思想：镜像反射（左右互换）。
# Homebrew 作者没写出来的那道题。
# 只需要把当前节点的左右手互换，然后顺便命令左右手各自去翻转它们自己的小弟。
# Python 允许一行完成左右赋值，极其优雅。

from typing import Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # 1. 终止条件：如果是空地，无树可翻，直接返回
        if not root:
            return None
        
        # 2. Python 魔法互换：把自己的左胳膊和右胳膊交叉互换！
        # 并且在互换的同时，命令左胳膊和右胳膊各自去翻转它们底下的小弟。
        root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        
        # 3. 翻转完毕，把自己（也就是整个翻新后的树）交出去
        return root
