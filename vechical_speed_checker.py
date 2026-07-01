print("------ Vehicle Speed Checker ------")

speed = int(input("Enter the speed of vehicle: "))
driver_name = input("Enter name of driver: ")

print("Driver name:", driver_name)
print("Speed:", speed)

if speed <= 40:
    print("Status: Safe Speed")

elif speed <= 80:
    print("Status: Drive Carefully")

else:
    print("Status: Over Speed - Fine Applied")

print("Thanks for using speed checker")
