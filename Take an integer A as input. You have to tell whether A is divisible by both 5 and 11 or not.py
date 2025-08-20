a = int(input("Enter an integer A to check its divisibility by 5 and 11: "))
if a % 5 == 0 and a % 11 == 0:
    print(f"{a} is divisible by both 5 and 11.")
else:
    print(f"{a} is not divisible by both 5 and 11.")