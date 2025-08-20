number = int(input("Enter a number to check if it's divisible by 7 or ends in 5: "))
if number % 7 == 0 or abs(number) % 10 == 5:
    print(f"{number} is divisible by 7 or its last digit is 5.")
else:
    print(f"{number} does not meet the criteria.")