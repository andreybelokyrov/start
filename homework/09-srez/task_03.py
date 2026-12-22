start = int(input("Начало: "))
stop = int(input("Конец: "))
step = int(input("Шаг: "))

part = slice(start, stop, step)

print("start:", part.start)
print("stop:", part.stop)
print("step:", part.step)

nums = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(nums[part])
