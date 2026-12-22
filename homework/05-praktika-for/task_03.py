n = int(input("Количество оценок: "))
count = 0

for _ in range(n):
    if int(input("Оценка: ")) == 5:
        count += 1

print("Пятёрок:", count)
