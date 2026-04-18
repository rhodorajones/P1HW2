# Rhodora Jones
# April 18 2026
# P1HW2
# Homework Assignment for Module 3

print("This program calculates and displays travel expenses")
budget = int(input("Enter Budget: "))
location =(input("Enter your travel destination: "))
fuel = int(input("How much do you think you will spend on gas?: "))
accomodation = int(input("Aproximatley, how much will you need for accomodation/hotel?: "))
food = int(input("Last, how much do you need for food?: "))

print("--------------Travel Expenses---------------")
print(f"Location:{location}")
print(f"Budget:{budget}")
print(f"Fuel:{fuel}")
print(f"Accomdation:{accomodation}")
print(f"food:{food}")

budget_sum = fuel + accomodation + food
remaining_balance = budget - (fuel + accomodation + food)
print(f"Remaining Balance: {remaining_balance}")