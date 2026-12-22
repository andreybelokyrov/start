prices = [int(input("Цена: ")) for _ in range(5)]

for i in range(len(prices) - 1, -1, -1):
    print(prices[i])
