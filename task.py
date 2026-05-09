# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130,
    "MSFT": 320
}

portfolio = {}
total_investment = 0

# Number of stocks user wants to add
n = int(input("Enter number of stocks: "))

# Taking user input
for i in range(n):
    stock_name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        portfolio[stock_name] = quantity
    else:
        print("Stock not available in price list.")

# Calculating total investment
print("\nPortfolio Details:")

for stock, qty in portfolio.items():
    price = stock_prices[stock]
    investment = price * qty
    total_investment += investment

    print(f"{stock} -> Price: ${price}, Quantity: {qty}, Investment: ${investment}")

# Display total investment
print("\nTotal Investment Value = $", total_investment)

# Optional: Save result to a text file
save = input("\nDo you want to save the result in a file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Portfolio Details\n")
        
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            investment = price * qty
            file.write(f"{stock} -> Price: ${price}, Quantity: {qty}, Investment: ${investment}\n")

        file.write(f"\nTotal Investment Value = ${total_investment}")

    print("Portfolio saved in portfolio.txt")