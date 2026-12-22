nums = [int(input("Число: ")) for _ in range(6)]
total = 0

for i in range(len(nums)):
    if i % 2 == 0:
        total += nums[i]

print("Сумма:", total)
