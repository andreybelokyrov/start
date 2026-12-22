n = int(input("Количество дней: "))

cold = int(input("Температура: "))
day = 1

for i in range(2, n + 1):
    t = int(input("Температура: "))
    if t < cold:
        cold = t
        day = i

print(f"Холоднее всего: {cold} (день {day})")
