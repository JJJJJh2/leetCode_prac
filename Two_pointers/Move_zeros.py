n = int(input())
nums = list(map(int, input().split()))

left = 0 
for right in range(n):
    if nums[right] != 0:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1

print(*nums)

# 观察题目先得到输入的整数n和一个整数列表nums。
# 使用双指针方法，left指针从0开始，right则遍历整个数组。
# 当right指向的不为0时， 就将nums[left]和nums[right]交换
# 然后将left指针向右移动一位，继续遍历。
# 最后输出处理后的数组，所有的0都被移动到了数组的末尾，非零元素的相对顺序保持不变。