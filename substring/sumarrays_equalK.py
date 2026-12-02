k = int(input())
nums = list(map(int, input().split()))

count = 0
current_sum = 0 
prefix_count = {0: 1}

for num in nums:
    current_sum += num
    count += prefix_count.get(current_sum - k, 0)
    prefix_count[current_sum] = prefix_count.get(current_sum, 0) + 1
print(count)


# 根据题目先读取输入为目标sub array 和为k以及数组nums
# 初始化记录出现符合要求的子串个数count，当前位置到开头的和
# 创造dictionary用来记录每种前缀prefix的和出现了几次
# 对nums里的每个字符循环，依次相加。
# 得到current sum之后先减去k，得到target数之后在dictionary里寻找
# 找到了就在count+1，没有就不加
# 无论是否找到target，在dictionary里把这个数值的出现次数加一
# print结果