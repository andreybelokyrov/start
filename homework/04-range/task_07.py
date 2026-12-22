a = int(input("Старт, км: "))
d = int(input("Прирост, км: "))
n = int(input("Дней: "))

total = 0
for day in range(a, a + n * d, d):
    total += day

print("Всего:", total, "км")
