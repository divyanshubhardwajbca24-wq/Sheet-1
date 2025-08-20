numbers = input("Enter five numbers separated by spaces to find their average: ").split()
if len(numbers) != 5:
    print("Please enter exactly five numbers.")
else:
    num1, num2, num3, num4, num5 = map(float, numbers)
    average = (num1 + num2 + num3 + num4 + num5) / 5
    print(f"The average is: {average}")