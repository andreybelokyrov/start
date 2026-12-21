paid = input("Заказ оплачен (да/нет): ") == "да"
goods = input("Товар есть (да/нет): ") == "да"
addr = input("Адрес указан (да/нет): ") == "да"

print("Можно отправлять:", paid and goods and addr)
print("Позвонить покупателю:", paid and not addr)
