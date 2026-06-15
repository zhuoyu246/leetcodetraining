# 347. 前 K 个高频元素 (Top K Frequent Elements)
# 核心思想：桶排序（水桶法）。
# 因为一个数字最多出现的次数不可能超过数组的长度，
# 所以我们准备“数组长度 + 1”个空桶，桶的编号代表出现的频率。
# 把数字按照频率扔进对应的桶里，最后从后往前（频率最高）倒水，倒满 k 个为止。

import collections

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # 1. 统计每个数字出现的频率 (哈希表)
        count = collections.Counter(nums)
        
        # 2. 准备一排“水桶”。水桶的编号代表“出现的频率”。
        freq = [[] for _ in range(len(nums) + 1)]
        
        # 3. 把数字按照频率，扔进对应的水桶里
        for num, c in count.items():
            freq[c].append(num) 
        
        # 4. 从后往前（从出现频率最高的桶）开始倒水，直到装满 k 个为止
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                # 装满 k 个直接跑路
                if len(res) == k:
                    return res
                    
        return res
