# Mini Shopping Project using All Operators

print("===== MINI SHOPPING SYSTEM =====")

# Product details
notebook_price = 50
pen_price = 20

# Quantity
notebooks = 3
pens = 2

# Arithmetic Operators
notebook_total = notebooks * notebook_price
pen_total = pens * pen_price
total_bill = notebook_total + pen_total


balance = 300

# Assignment Operator
remaining_balance = balance
remaining_balance -= total_bill

print("\n--- BILL DETAILS ---")
print("Notebook Total:", notebook_total)
print("Pen Total:", pen_total)
print("Total Bill:", total_bill)
print("Remaining Balance:", remaining_balance)

# Comparison Operators
print("\n--- COMPARISON OPERATORS ---")
print("Bill greater than 100:", total_bill > 100)
print("Bill less than balance:", total_bill < balance)
print("Bill equal to 190:", total_bill == 190)

# Logical Operators
print("\n--- LOGICAL OPERATORS ---")
print("Can buy items:", total_bill < balance and balance > 0)
print("Balance not zero:", not(balance == 0))

# Membership Operators
items = ["notebook", "pen", "pencil", "eraser"]

print("\n--- MEMBERSHIP OPERATORS ---")
print("pen in items:", "pen" in items)
print("scale not in items:", "scale" not in items)






