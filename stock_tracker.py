stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420
}

total_investment = 0

print("Stock Portfolio Tracker")
print("-----------------------")

while True:
    stock_name = input("Enter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stocks:
        print("Stock not available.")
        continue

    quantity = int(input("Enter quantity: "))

    investment = stocks[stock_name] * quantity
    total_investment += investment

    print("Investment for", stock_name, "=", investment)

print("\nTotal Investment Value =", total_investment)
print("Thank you!")