# 1. 两数之和 (Two Sum)
# 核心思想：使用哈希表（字典）充当“通缉令”。
# 每遍历到一个数字，就去查它需要的“另一半”在不在通缉令里；
# 如果不在，就把自己挂上通缉令（记录自己的值和索引）。

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # 哈希表，用来存访问过的数字和它的索引： {数字: 索引}
        wanted = {} 
        
        for i, num in enumerate(nums):
            # 算出需要的另一半
            need = target - num
            
            # 如果另一半已经在通缉令里了，直接收网抓人
            if need in wanted:
                return [wanted[need], i]
            
            # 如果还没遇到另一半，就把自己挂上去，等待后面的数字来找
            wanted[num] = i
        
        return []
