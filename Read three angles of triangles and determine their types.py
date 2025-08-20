angle1 = int(input("Enter the first angle of the triangle: "))
angle2 = int(input("Enter the second angle: "))
angle3 = int(input("Enter the third angle: "))

if angle1 + angle2 + angle3 == 180 and angle1 > 0 and angle2 > 0 and angle3 > 0:
    if angle1 == 90 or angle2 == 90 or angle3 == 90:
        print("This is a Right triangle.")
    elif angle1 > 90 or angle2 > 90 or angle3 > 90:
        print("This is an Obtuse triangle.")
    else:
        print("This is an Acute triangle.")
else:
    print("The given angles do not form a valid triangle.")