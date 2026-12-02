s = input()
p = input()

p_count = {}
k = len(p)
result = []

for char in p:
    p_count[char] = p_count.get(char, 0) + 1

s_count = {}
for i in range(k):
    char = s[i]
    s_count[char] = s_count.get(char, 0) + 1

if s_count == p_count:
        result.append(0)

for i in range(1, len(s) - k + 1):
    left_char = s[i - 1]
    right_char = s[i + k - 1]
    s_count[left_char] -= 1
    s_count[right_char] = s_count.get(right_char, 0) + 1
    if s_count[left_char] == 0:
        del s_count[left_char]
    if s_count == p_count:
        result.append(i)

# 先阅读题目得到输入为目标字符串p和大字符串s
# 用dictionary记录每个出现的字符以及他们出现的次数
# 先统计目标字符串p里每个字符出现的字符以及他们的次数
# 再create第一个window用来首先统计大字符串s里的前len(p)个字符
# 用dictionary记录他们以及出现的次数，再和p_count进行第一次比较
# 然后准备移动比较，先找到当前最左边和最右边的即将加入的字符
# 每次把左边字符对应value减1然后右边的新字符加入dictionary
# 如果左边减去的字符value为0则删除这个key
# 再次比较如果相同就加入result