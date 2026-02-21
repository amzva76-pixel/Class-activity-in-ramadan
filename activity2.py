actual_amount =float(input("Please enter the actual amount price:"))
sale_amount = float(input("Please enter the saled amount:"))

if (sale_amount > actual_amount):
    amount = sale_amount - actual_amount
    print("Total Profit = {0}".format(amount))
    
else:
    print("No Profit!!!")