
# Stock Portfolio Tracker

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 190,
    "MSFT": 420
}

portfolio = {}
total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")
print("\nAvailable Stocks:")

for stock, price in stocks.items():
    print(stock, ":", "$", price)

while True:
    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stocks:
        print("Invalid stock name! Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        investment = stocks[stock_name] * quantity

        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
        total_investment += investment

        print("Investment value: $", investment)

    except ValueError:
        print("Please enter a valid whole number.")

print("\n===== YOUR PORTFOLIO =====")

for stock, quantity in portfolio.items():
    value = stocks[stock] * quantity
    print(stock, "| Quantity:", quantity, "| Value: $", value)

print("\nTotal Investment: $", total_investment)

# Save portfolio to a text file
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO REPORT\n")
    file.write("======================\n")

    for stock, quantity in portfolio.items():
        value = stocks[stock] * quantity
        file.write(f"{stock} | Quantity: {quantity} | Value: ${value}\n")

    file.write(f"\nTotal Investment: ${total_investment}\n")

print("\nPortfolio saved successfully in portfolio.txt")
