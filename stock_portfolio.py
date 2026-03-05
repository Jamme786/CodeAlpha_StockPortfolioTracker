# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130
}

total_investment = 0

print("Stock Portfolio Tracker")

while True:
    stock = input("Enter stock name (or type 'exit' to finish): ").upper()

    if stock == "EXIT":
        break

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))
        price = stock_prices[stock]

        investment = price * quantity
        total_investment += investment

        print(f"Investment in {stock}: ${investment}")

    else:
        print("Stock not available in list")

print("\nTotal Investment Value:", total_investment)

# Save result to a file
with open("portfolio.txt", "w") as file:
    file.write(f"Total Investment Value: ${total_investment}")

print("Portfolio saved in portfolio.txt")