a = int(input("Enter the first number (A) to find the minimum: "))
b = int(input("Enter the second number (B): "))
c = int(input("Enter the third number (C): "))

if a <= b and a <= c:
    print(f"The minimum element is: {a}")
elif b <= a and b <= c:
    print(f"The minimum element is: {b}")
else:
    print(f"The minimum element is: {c}")