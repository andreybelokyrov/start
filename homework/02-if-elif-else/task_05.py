b = int(input("Заряд, %: "))

if b <= 15:
    print("Критический заряд")
elif b <= 50:
    print("Низкий заряд")
elif b <= 99:
    print("Нормальный заряд")
else:
    print("Батарея заряжена")
