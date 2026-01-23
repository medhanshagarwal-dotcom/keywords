def bill(total,paid):
    return total-paid
total=int(input("Enter the total bill amount: "))
paid=int(input("Enter amount paid: "))

print(bill(total,paid))