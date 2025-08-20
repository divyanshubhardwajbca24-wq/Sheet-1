percentage = float(input("Enter the percentage to find the grade: "))

if percentage > 85:
    print("Grade: A+")
elif percentage >= 65:
    print("Grade: A")
elif percentage >= 45:
    print("Grade: B")
elif percentage >= 25:
    print("Grade: C")
else:
    print("Grade: D")