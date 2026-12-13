# Problem 1
# Search the list and print whether "tiger" is found.
animals = ["cat", "dog", "tiger", "lion"]
for i in range(len(animals)):
    if animals[i] == "tiger":
        print(i)


# Problem 2
# Count how many words have length greater than 5.
words = ["python", "cat", "elephant", "dog", "computer"]
count = 0
for i in range(len(words)):
    if len(words[i]) > 5:
        count += 1
print(count)


# Problem 3
# Find and print the sum of all the numbers greater than 25 in the list.
numbers = [10, 32, 27, 8, 50]
num_bigger_25 = 0
for i in range(len(numbers)):
    if numbers[i] > 25:
        num_bigger_25 += (numbers[i])
print(num_bigger_25)

# Problem 4
# Find and print the biggest number in the list.
nums = [12, 7, 33, 5]
biggest_num = nums[0]
for i in range(len(nums)):
    if nums[i] > biggest_num:
        biggest_num = nums[i]
print(biggest_num)


# Problem 5
# Find and print the biggest number less than 100 in the list.
nums = [104, 99, 86, 120, 101]
biggest_num = 0
for i in range(len(nums)):
    if (100 > nums[i] > biggest_num):
        biggest_num = nums[i]
print(biggest_num)