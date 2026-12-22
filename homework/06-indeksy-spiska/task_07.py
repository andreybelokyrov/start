nums = [int(input("Запрос: ")) for _ in range(6)]
count = 0

for i in range(len(nums) - 1):
    if nums[i] == nums[i + 1]:
        count += 1

print("Повторов подряд:", count)
