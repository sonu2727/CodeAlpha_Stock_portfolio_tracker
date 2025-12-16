# Stock Portfolio Tracker

def stock_tracker():
    # Hardcoded stock prices
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 135,
        "AMZN": 145
    }

    portfolio = {}
    total_value = 0

    print("\n📈 Welcome to Stock Portfolio Tracker")
    print("Available stocks:", ", ".join(stock_prices.keys()))

    while True:
        stock = input("\nEnter stock name (or 'done' to finish): ").upper()

        if stock == "DONE":
            break

        if stock not in stock_prices:
            print("❌ Stock not available.")
            continue

        quantity = int(input("Enter quantity: "))
        portfolio[stock] = quantity

    print("\n📊 Portfolio Summary")
    print("-" * 30)

    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        value = price * qty
        total_value += value
        print(f"{stock}: {qty} shares × ₹{price} = ₹{value}")

    print("-" * 30)
    print(f"💰 Total Investment Value: ₹{total_value}")

    # Save to file
    save = input("\nDo you want to save this to a file? (yes/no): ").lower()

    if save == "yes":
        with open("portfolio.txt", "w") as file:
            file.write("Stock Portfolio Summary\n")
            file.write("-" * 30 + "\n")
            for stock, qty in portfolio.items():
                file.write(f"{stock} - {qty} shares\n")
            file.write(f"\nTotal Investment: ₹{total_value}")

        print("✅ Portfolio saved to portfolio.txt")

# Run the program
stock_tracker()
