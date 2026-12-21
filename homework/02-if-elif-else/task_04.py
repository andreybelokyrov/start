start = int(input("Начало интервала, ч: "))
end = int(input("Конец интервала, ч: "))
arrive = int(input("Курьер приехал, ч: "))

if start <= arrive <= end:
    print("Вовремя")
elif arrive < start:
    print("Раньше интервала")
else:
    print("Опоздание на", arrive - end, "ч")
