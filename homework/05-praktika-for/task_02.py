n = int(input("Количество этапов: "))
total = 1

for _ in range(n):
    total *= int(input("Коэффициент: "))

print(f"Итого в {total} раз")
