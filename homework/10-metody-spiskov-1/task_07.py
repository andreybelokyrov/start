n1 = int(input("Количество изделий первого филиала: "))
first = [int(input("Артикул: ")) for _ in range(n1)]

n2 = int(input("Количество изделий второго филиала: "))
second = [int(input("Артикул: ")) for _ in range(n2)]

first.extend(second)
print(first)
print("Всего:", len(first))
