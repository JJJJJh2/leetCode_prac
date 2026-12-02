n = int(input())
height = list(map(int, input().split()))

left = 0
right = n - 1
max_water = 0

while left < right:
    width = right - left
    min_height = min(height[left], height[right])
    water = width * min_height
    max_water = max(max_water, water)
    if height[left] < height[right]:
        left += 1
    else:
        right -= 1
print(max_water)

# 观察题目先得到输入的整数n和一个整数列表height。
# 使用双指针方法，left指针从0开始，right指针从n-1开始。
# 计算当前left和right指针之间的宽度width，以及两者高度的最小值min_height。
# 然后计算当前的水量water，并更新最大水量max_water。
# 接着根据height[left]和height[right]的大小关系，移动较小高度的指针，以尝试找到更大的水量。
# 因为移动时宽度会减小，所以只有移动较小高度的指针才有可能找到更大的水量。
# 最后输出最大水量max_water。

