n = int(input())
height = list(map(int, input().split()))

water = 0
left = 0
right = n - 1
left_max = 0
right_max = 0

while left < right:
    left_max = max(left_max, height[left])
    right_max = max(right_max, height[right])
    if left_max < right_max:
        water += left_max - height[left]
        left += 1
    else:
        water += right_max - height[right]
        right -= 1

print(water)

# 观察题目先得到输入的整数n和一个整数列表height。
# 使用双指针方法，left指针从0开始，right指针从n-1开始。
# 同时记录目前为止left和right指针所能达到的最大高度left_max和right_max。
# 在每次循环中，比较left_max和right_max的大小。
# 如果left_max小于right_max，说明左边的高度限制了water大小
# 所以计算当前left位置的水量，并将left指针右移。
# 如果right_max小于等于left_max，说明右边的高度限制了water大小
# 所以计算当前right位置的水量，并将right指针左移。
# 最后输出总的水量water。