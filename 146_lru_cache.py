# 146. LRU 缓存 (LRU Cache)
# 核心思想：哈希表 + 双向链表。
# Python 里的 OrderedDict 就是完美结合体。
# 每次访问或修改，就把元素“拔出来”，再“插回队尾”（标榜为最新使用）。
# 如果超载了，就把“队头”（最久没用的）踢掉。

from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        # OrderedDict 内部维护了插入顺序（左边头，右边尾）
        self.cache = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
            
        # 如果有人用了这个 key，说明它是“新鲜”的
        # 把它拔出来，重新插回队尾（最右边）
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            # 如果已经存在，直接更新它的值
            self.cache[key] = value
            # 同样，既然被操作了，就是“新鲜”的，移到队尾
            self.cache.move_to_end(key)
        else:
            # 如果是新来的，加进队尾
            self.cache[key] = value
            
        # 检查是否超载（超过容量）
        if len(self.cache) > self.capacity:
            # 超载了，把最老的人（也就是排在最左边/队头的人）踢掉
            # popitem(last=False) 意思是踢掉队头
            self.cache.popitem(last=False)

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
