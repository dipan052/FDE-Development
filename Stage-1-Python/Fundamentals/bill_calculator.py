item1 = int(input("Enter the quantity of the first item: "))
item2 = int(input("Enter the quantity of the secind item: "))

price1 = float(input("Enter the price of the first item: "))
price2 = float(input("Enter the price of the second item: "))

tax = 0.18

total_cost = (item1 * price1) + (item2 * price2)
total_tax = total_cost * tax
bill_amount=total_cost+total_tax
print(f"Your total bill amount is: {bill_amount}")