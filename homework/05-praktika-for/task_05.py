n = int(input("Количество заказов: "))
total = 0

for _ in range(n):
    x = int(input("Сумма заказа: "))
    if x % 2 == 0:
        total += x

print("Сумма чётных:", total)
