# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 150
}

total_investment = 0
portfolio_details = []

print("📈 Welcome to Likitha's Stock Portfolio Tracker")

# Number of stocks
num_stocks = int(input("Enter number of stocks: "))

for i in range(num_stocks):

    stock_name = input("\nEnter stock name: ").upper()

    # Check stock exists
    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock_name] * quantity
        total_investment += investment

        portfolio_details.append(
            f"{stock_name} - Quantity: {quantity}, "
            f"Investment: ${investment}"
        )

        print(f"✅ {stock_name} added successfully")

    else:
        print("❌ Stock not found in tracker")


# Portfolio summary
print("\n📊 Portfolio Summary")

for item in portfolio_details:
    print(item)

print(f"\n💰 Total Investment Value: ${total_investment}")


# Save result in text file
file = open("portfolio_summary.txt", "w")

file.write("Stock Portfolio Summary\n")
file.write("--------------------------\n")

for item in portfolio_details:
    file.write(item + "\n")

file.write(
    f"\nTotal Investment Value: ${total_investment}"
)

file.close()

print("\n✅ Portfolio saved in portfolio_summary.txt")