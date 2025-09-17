price = float(input("Enter original price of the item?"))
discount_percent = float(input("Enter discount% ?"))
if discount_percent < 20:
 print(price) 
elif discount_percent >= 20:
 calculate_discount = price - ((discount_percent * price)/100)
 print(calculate_discount)