stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320,
    "AMZN": 150
}

total = 0

while True:
    stock = input("Enter stock name (or type DONE to finish): ").upper()

    if stock == "DONE":
        break

    if stock in stocks:
        quantity = int(input("Enter quantity: "))
        total = total + (stocks[stock] * quantity)
    else:
        print("Stock not found.")

print("\nTotal Investment Value = $", total)

with open("result.txt", "w") as file:
    file.write("Total Investment Value = $" + str(total))

print("Result saved in result.txt")