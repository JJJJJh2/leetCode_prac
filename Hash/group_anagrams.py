n = int(input())
strs = []
for i in range (n):
    word = input()
    strs.append(word)

groups = {}

for word in strs:
    sorted_word = ''.join(sorted(word))
    if sorted_word not in groups:
        groups[sorted_word] = []
    groups[sorted_word].append(word)

result = list(groups.values())
print(result)

# 观察题目先得到先得到输入字符串列表strs
# 假设共有n个字符串，再让user依次输入并且append到strs列表中。
# 然后用字典groups用来记录遍历过的字符串
# key是排序后的字符串，value是一个列表，存储所有与该key相同的字符串。
# 对strs中的每个字符串，先将其排序得到sorted_word。
# 如果sorted_word不在groups中，新建一个key，对应value为空列表。
# 然后将当前字符串word添加到对应的value列表中。
# 最后将groups的所有value转换为列表result并输出。
    