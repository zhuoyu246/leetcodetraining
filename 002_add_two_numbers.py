# 2. 两数相加 (Add Two Numbers)
# 核心思想：模拟小学二年级的竖式加法。
# 从个位开始相加，满 10 进 1。
# 面试必备套路：1. 使用 dummy 假头（哨兵节点）；2. while l1 or l2 or carry 处理长短不一和最后剩余进位。

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: ListNode, l2: ListNode) -> ListNode:
        # 套路一：建一个“假头”（哨兵节点），方便我们无脑往后面接答案
        dummy = ListNode(0)
        curr = dummy 
        
        # 记录进位
        carry = 0
        
        # 套路二：只要 l1 没完，或者 l2 没完，或者进位还没清零，就一直算！
        while l1 or l2 or carry:
            # 拿到当前位的值，如果没有了就当成 0
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            
            # 算总和：队伍1 + 队伍2 + 上次留下来的进位
            total = v1 + v2 + carry
            
            # 套路三：算出进位和余数。// 求商作进位，% 求余作本位
            carry = total // 10   
            val = total % 10      
            
            # 接上新节点
            curr.next = ListNode(val)
            
            # 所有人往前走一步
            curr = curr.next
            if l1: l1 = l1.next
            if l2: l2 = l2.next
            
        # 返回假头后面的真正答案起点
        return dummy.next
