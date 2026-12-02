n = int(input())
nums = list(map(int, input().split()))

nums.sort()
result = []

for i in range(n - 2):
    if i > 0 and nums[i] == nums[i - 1]:
        continue
    left = i + 1
    right = n - 1
    while left < right:
        total = nums[i] + nums[left]+ nums[right]
        if total < 0:
            left += 1
        elif total > 0:
            right -= 1
        else:
            result.append([nums[i], nums[left], nums[right]])
            left += 1
            right -= 1
            while left < right and nums[left] == nums[left - 1]:
                left += 1
            while left < right and nums[right] == nums[right + 1]:
                right -= 1
print(result)         

# 观察题目先得到输入的整数n和一个整数列表nums。
# 先对数组nums进行排序，然后使用双指针方法。
# 循环nums数组，先选定固定nums[i]作为第一个元素
# 然后使用left标注i左边第一个元素，right标注数组最后一个元素
# 计算三个数的和total
# 如果total小于0，说明需要更大的数，所以left右移
# 如果total大于0，说明需要更小的数，所以right左移
# 如果total等于0，说明找到了一个三元组，将其加入结果result中
# 然后继续移动left和right
# 为了避免重复的三元组，先同时移动left和right
# 然后在移动left时，如果nums[left]和前一个元素相同，则继续移动left
# 在移动right时，如果nums[right]和后一个元素相同，则继续移动right
# 最后输出所有不重复的三元组result。
