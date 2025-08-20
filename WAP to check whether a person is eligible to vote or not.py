age = int(input("Enter the person's age to check for voting eligibility: "))
if age >= 18:
    print("The person is eligible to vote.")
else:
    print("The person is not eligible to vote.")

# --- Problem 9: WAP to check whether a year is a leap year or not. ---
year = int(input("Enter a year to check if it's a leap year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")