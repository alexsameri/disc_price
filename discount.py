def calculate_discount(price, discount_price):
    '''Calculating the discounted price'''
    if discount_price >= 0.2:
        return (1-discount_price)*price
    else:
        return price

price = int(input("Input your price: "))

print(calculate_discount(price, 0))
