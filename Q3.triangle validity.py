angle1 =int(input("enter angle1 :"))
angle2 =int(input("enter angle2 :"))
angle3 =int(input("enter angle3 :"))

sum_of_angles = angle1  + angle2 + angle3

if sum_of_angles == 180  and angle1 >0 and angle2 > 0 and angle3> 0:
    print("the triangle is valid")

else:
    print ("triangle is not valid")     
