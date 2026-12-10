def calculate_change(paid, price):
    change = paid - price
    return change

snack_price = 25

print("=============================================================")
print("=======================Vending Machine=======================")
print("=====Welcome to the Vending Machine! Please select a snack.=====")
print("==============================================================")
print()
print("The accepted coins are: 1, 5, 10 and 25 cents.")

total_paid = 0
coins_inserted = 0
while True:
    coin = int(input("Please insert a coin: "))
    if coin not in [1, 5, 10, 25]:
        print("Invalid coin. Please insert a valid coin.")
        continue
    total_paid += coin
    coins_inserted += 1
    print(f"Total paid: {total_paid} cents")

    if total_paid >= snack_price:
        print("You have paid enough for the snack.")
        break

    
    
change_due = calculate_change(total_paid, snack_price)
print("Dispensing snack...")

if change_due == 0:
    pass
else:
    print(f"Please take your change: {change_due} cents")


print("\n===============PURCHASE SUMMARY================")
print("Snack price:", snack_price, "cents")
print("Total paid:", total_paid, "cents")
print("Change due:", change_due, "cents")