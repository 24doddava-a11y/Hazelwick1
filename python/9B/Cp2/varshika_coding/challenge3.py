items = int(input("Enter how many items you want to by: "))
i = 0
p = 0
for i in range(items):
    price = float(input("Enter the price of the item: "))
    p = p + price
    if price >= 20:
        price = (price/100)*20
        print(price)
    else:
        print(price)