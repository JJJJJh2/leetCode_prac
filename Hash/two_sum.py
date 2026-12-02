n = int(input())
nums = list(map(int, input().split()))
target = int(input())

seen = {}

for i in range(n):
    need = target - nums[i]
    if need in seen:
        print(seen[need], i)
        break  
    seen[nums[i]] = i

# 观察题目以后先判断需要获得输入列表nums和目标数值target
# 然后使用一个字典seen来存储已经遍历过的数字及其索引。
# 对nums中的每个数字，计算出需要的另一个数字need。
# 如果need已经在seen中， 说明已经找到了想要的数值，输出下标
# 如果没有找到，继续将当前数字和其索引存入seen字典中。