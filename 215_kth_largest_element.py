# 215. 数组中的第K个最大元素 (Kth Largest Element in an Array)
# 核心思想：最小堆（VIP 俱乐部保安）。
# 维护一个大小正好为 K 的最小堆。
# 堆顶永远是俱乐部里“最弱”的人。如果外面来个新人比他强，就把堆顶踢走，新人入局。
# 最后遍历完，堆顶那个人就是全场第 K 大的元素。

import heapq

class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        # 用数组前 k 个元素初始化俱乐部
        min_heap = nums[:k]
        # 原地排好序，让最弱的人（最小的数）站到最前面（堆顶）
        heapq.heapify(min_heap)
        
        # 考察剩下的所有人
        for num in nums[k:]:
            # 只有比目前俱乐部里最弱的人还强，才有资格进去
            if num > min_heap[0]:
                # 极其优雅的并发操作：把堆顶踢掉，同时把新人加进去，并重新排好序
                heapq.heappushpop(min_heap, num)
                
        # 所有人考察完毕，堆顶就是那个第 K 大的守门员
        return min_heap[0]
