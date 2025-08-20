number = int(input("Enter a number to check if it's divisible by 3 and its last digit is 4: "))
if number % 3 == 0 and number % 10 == 4:
    print(f"{number} is divisible by 3 and its last digit is 4.")
else:
    print(f"{number} does not meet the criteria.")