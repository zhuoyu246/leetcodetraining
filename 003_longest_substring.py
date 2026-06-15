# 3. 无重复字符的最长子串 (Longest Substring Without Repeating Characters)
# 核心思想：滑动窗口（双指针）。
# 像游览车一样，右指针不断扩大窗口探索新景点；
# 一旦遇到重复景点，左指针马上收缩，把重复的那个踢出去。

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # 使用集合当做“小本本”，记录当前窗口里出现过的字符
        window = set()
        left = 0
        max_len = 0
        
        # right 指针主动往右探索
        for right in range(len(s)):
            char = s[right]
            
            # 遇到重复字符，触发紧急刹车，左边开始踢人，直到把重复的那个踢出去为止
            while char in window:
                window.remove(s[left])
                left += 1
                
            # 把当前不重复的字符加进窗口
            window.add(char)
            
            # 实时更新见过的最长窗口长度
            max_len = max(max_len, right - left + 1)
            
        return max_len
