cat = input("Категория: ")
s = float(input("Сумма покупки, руб.: "))

if cat == "азс":
    cash = s * 0.05
elif cat == "аптека":
    cash = s * 0.03
elif cat == "супермаркет":
    cash = s * 0.01
else:
    cash = 0

print(f"Кешбэк: {cash:.2f} руб.")
