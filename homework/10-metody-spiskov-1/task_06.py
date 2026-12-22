n = int(input("Количество цен: "))
prices = [int(input("Цена: ")) for _ in range(n)]
new_price = int(input("Новая цена: "))

pos = 0
while pos < len(prices) and prices[pos] < new_price:
    pos += 1

prices.insert(pos, new_price)
print(prices)
