# 4. Missing Number
nums = [9, 6, 4, 0, 1]
nums.sort()
m = max(nums)
for i in range(m):
    if i not in nums:
        print(i)