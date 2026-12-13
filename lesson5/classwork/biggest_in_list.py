nums = [5, 9, 1, 3, 7, 5, 3, 7]
print(nums)

biggest_num = nums[0]
for i in range(len(nums)):
    if nums[i] > biggest_num:
        biggest_num = nums[i]
print(biggest_num)