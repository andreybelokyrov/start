ticket = input("Билет: ")
train = ticket[0:4]
wagon_class = ticket[4:5]
wagon = ticket[5:7]
seat = ticket[7:8]

print(f"Поезд {train}, вагон {wagon}, класс {wagon_class}, место {seat}")
