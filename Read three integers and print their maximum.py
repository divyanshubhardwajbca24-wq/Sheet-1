a = int(input("Enter the first integer: "))
b = int(input("Enter the second integer: "))
c = int(input("Enter the third integer: "))

max_num = a
if b > max_num:
    max_num = b
if c > max_num:
    max_num = c
    
print(f"The maximum of the three numbers is: {max_num}")