n = int(input())
nums = list(map(int, input().split()))

num_set = set(nums)


longest = 0
for num in num_set:
    if num - 1 not in num_set:
        current = num
        length = 1
        while current + 1 in num_set:
            current += 1
            length += 1
        longest = max(longest, length)
print(longest)

# 观察题目先得到输入的整数n和一个整数列表nums。
# 把nums转换成一个set num_set，去掉重复的方便查找
# 遍历num_set里每个num，如果num-1不在其中证明num是一个序列的起点
# 然后用while循环不断查找num+1是否在num_set中，直到找不到为止
# 每次找到一个连续的数就将length加1，最后更新longest为当前最长的长度
# 然后会查找另一次序列并且每次都和longest比较，最后输出最长的长度。
