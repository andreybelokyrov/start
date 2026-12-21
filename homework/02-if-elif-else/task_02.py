l = int(input("Длина, см: "))
w = int(input("Ширина, см: "))
h = int(input("Высота, см: "))
weight = float(input("Вес, кг: "))

if l <= 55 and w <= 40 and h <= 20 and weight <= 10:
    print("Можно взять в салон")
else:
    print("Нужно сдать в багаж")
