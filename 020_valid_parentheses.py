# 20. 有效的括号 (Valid Parentheses)
# 核心思想：栈（垃圾桶/消消乐）。
# 遇到左括号，就把对应的右括号扔进垃圾桶里（压栈）；
# 遇到右括号，看看是不是刚好和垃圾桶最上面的匹配，匹配就扔掉（出栈），否则就是错的。

class Solution:
    def isValid(self, s: str) -> bool:
        # 用字典建立左右括号的配对关系
        mapping = {"(": ")", "{": "}", "[": "]"}
        # 我们的垃圾桶（栈）
        stack = []
        
        for char in s:
            if char in mapping:
                # 遇到左括号，直接把它的“另一半”压入栈中，等待以后来消除
                stack.append(mapping[char])
            else:
                # 遇到右括号：
                # 1. 如果垃圾桶是空的（说明没有左括号和它配对）
                # 2. 或者垃圾桶最上面那个不是它（说明括号类型不匹配）
                if not stack or stack.pop() != char:
                    return False
                    
        # 最后检查垃圾桶是不是空的，空了才说明全部消除完了
        return not stack
