from collections import Counter

with open("input_day_1.txt","r") as f:
    nums = f.read()
    nums = nums.split()
    nums = [int(n)for n in nums]
print(Counter(nums))



