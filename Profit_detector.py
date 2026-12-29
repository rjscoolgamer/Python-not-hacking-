actual_price = int(input("Enter the actual price of the product: "))
selling_price = int(input("Enter the selling price of the product: "))
if selling_price > actual_price:
    profit = selling_price - actual_price
    print(f"Profit: ${profit}")
else:
    loss = actual_price - selling_price
    print(f"Loss: ${loss}")