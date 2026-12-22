prices = [120, 80, 450, 45, 990, 300]
limit = int(input("Порог цены, руб.: "))

count = 0
for p in prices:
    if p > limit:
        count += 1

print("Дороже порога:", count)
