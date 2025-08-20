a = int(input("Enter the first angle of the triangle: "))
b = int(input("Enter the second angle: "))
c = int(input("Enter the third angle: "))

if a + b + c == 180 and a > 0 and b > 0 and c > 0:
    print("The triangle is valid.")
else:
    print("The triangle is not valid.")