p = float(input("Давление, бар: "))

if p < 2.2:
    print("Подкачайте шины")
elif p <= 2.5:
    print("Давление в норме")
else:
    print("Снизьте давление")
