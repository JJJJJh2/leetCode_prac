s = input()

left = 0
right = 0
max_length = 0

seen = set()

for right in range(len(s)):
    while s[right] in seen:
        seen.remove(s[left])
        left += 1
    seen.add(s[right])
    max_length = max(max_length, right - left + 1)

print(max_length)

# 首先读题判断输入可以直接为一个string
# 接着用滑动窗口判断最长字符串
# 先设立最左边为起点，然后向右扩展窗口
# 用set存储已经出现过的字符，从left开始，range为整个字符串长度
# 逐个判断当前字符是否在set中，用while循环，如果在set中就不断把最左边的移除
# 直到当前字符不在set中，再把当前的right字符加入set中，更新最大长度
# 最后输出最大长度