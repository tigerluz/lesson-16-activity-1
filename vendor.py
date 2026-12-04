def calculate_change (paid, price):
    change = paid - price
    return change
snack_price = 25
print(" ====== Snack Vending Machine ======")
print(f"This snack cost {snack_price} units.")
print("Accepted coins : 1, 5, 10, 25/n")
total_inserted = 0
coins_inserted = 0
while True:
    coin = int(input("Insert a coin (1, 5, 10, 25): "))
    if coin != 1 and coin !=5 and coin != 10 and coin != 25:
        print("Invalid coin. Please insert a valid coin.")
        continue
    total_inserted += coin
    coins_inserted += 1
    while True:
        coin = int(input("Insert a coin (1, 5, 10, 25): "))
        if coin != 1 and coin !=5 and coin != 10 and coin != 25:
            print("Invalid coin. Please insert a valid coin.")
            continue
        total_inserted += coin
        coins_inserted += 1
        if total_inserted >= snack_price:
            change = calculate_change(total_inserted, snack_price)
            print(f"Dispensing snack...")
            print(f"Change returned: {change} units.")
            break
        change_due = calculate_change(total_inserted, snack_price)
        print("Dispensing your  snack....")
        if change_due == 0:
            pass
        else:
            print(f"Change due: {change_due} units.")
            print("/n====== Purchase Summary ======")
            print(" Snack Price: ", snack_price)
            print("Coins Inserted: ", coins_inserted)
            print("Total Paid: ", total_inserted)
            print("Change Given: ", change_due)
            print("===================================")
            print("Thank you for your purchase!")
