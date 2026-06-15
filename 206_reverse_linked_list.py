# 206. 反转链表 (Reverse Linked List)
# 核心思想：双指针（过河拆桥）。
# 准备一个 None 当作前任 (prev)，当前节点是 current。
# 每次把 current 的 next 指向前任，然后大家一起往前走一步。
# 关键是要先找个临时工 (nxt) 把 current 的下一步存起来，不然桥拆了就过不去了。

from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # prev 指向“前一个节点”，一开始是空的
        prev = None
        # curr 指向“当前节点”，从头开始
        curr = head
        
        while curr:
            # 1. 找个临时工把下一步存起来（不然待会线断了就找不到路了）
            nxt = curr.next
            
            # 2. 核心翻转动作：拆掉原来的线，指向前一个节点
            curr.next = prev
            
            # 3. 大家一起往前走一步
            prev = curr   # 前任变成当前节点
            curr = nxt    # 当前节点走到下一步
            
        # 当 curr 走到空的时候，prev 刚好停在原来链表的最后一个节点，也就是新链表的头
        return prev
