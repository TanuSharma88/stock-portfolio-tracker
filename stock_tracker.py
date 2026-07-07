# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_value = 0

print("=" * 50)
print("📈 Welcome to Stock Portfolio Tracker")
print("=" * 50)

while True:
    stock = input("\nEnter Stock Symbol (AAPL, TSLA, GOOGL, MSFT, AMZN): ").upper()

    if stock not in stock_prices:
        print("❌ Stock not available.")
        continue

    quantity = int(input("Enter Quantity: "))

    portfolio[stock] = portfolio.get(stock, 0) + quantity

    choice = input("Do you want to add another stock? (yes/no): ").lower()

    if choice != "yes":
        break

print("\n========== Portfolio Summary ==========")

for stock, quantity in portfolio.items():
    investment = stock_prices[stock] * quantity
    total_value += investment

    print(f"{stock} : {quantity} shares × ${stock_prices[stock]} = ${investment}")

print("--------------------------------------")
print(f"Total Investment Value = ${total_value}")

# Save report
with open("portfolio_report.txt", "w") as file:
    file.write("STOCK PORTFOLIO REPORT\n")
    file.write("=" * 30 + "\n")

    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity
        file.write(f"{stock} : {quantity} shares = ${investment}\n")

    file.write("-" * 30 + "\n")
    file.write(f"Total Investment Value = ${total_value}")

print("\n✅ Portfolio report saved as 'portfolio_report.txt'")