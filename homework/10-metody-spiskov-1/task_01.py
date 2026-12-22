items = []

while True:
    s = input("Товар: ")
    if s == "хватит":
        break
    items.append(s)

print(items)
print("Товаров:", len(items))
