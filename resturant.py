# Task: Restaurant Bill Calculator

# Write a program that uses functions with arguments to calculate a restaurant bill.

# Requirements
# Create a function called calculate_total(meal_cost, tax_rate).
# It should calculate the tax amount.
# It should return the total bill including tax.

# Create a function called display_bill(customer_name, total).
# It should print a formatted bill showing the customer's name and total amount to pay.

# Ask the user for:
# Their name
# The meal cost
# Use a tax rate of 10%.


#How it should appear
# Enter your name: Sarah
# Enter meal cost: 25

# Customer: Sarah
# Total Bill: £27.50



def calculate_total(meal_cost,tax_rate):
    tax = (tax_rate/100)*(meal_cost)
    total = meal_cost + tax
    return total



def display_bill(customer_name,total):
    print("-----------Your Bill -------------")
    print(f"Customer: {customer_name}")
    print(f"Total: ${total:.2f}")
    print("----------------------------------")

# calculate_total(23,10)
# display_bill("Ekwe",23)

user_name = input("Enter your name: ")
meal_cost_main = float(input("Enter the cost of meal: "))
tax_rate_main = 10

main_total = calculate_total(meal_cost_main,tax_rate_main)
display_bill(user_name,main_total)