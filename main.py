print("Select your ride")
print("1. Bike")
print("2. Car")

choice = int(input("Enter your choice (1 or 2):"))

if (choice == 1):
    print("What type of bike?")
    print("1. Scooty")
    print("2. Scooter")
    
    choiceB2 = int(input("Enter your choice (1 or 2):"))
    if (choiceB2 == 1):
        print("You have selected Scooty")
    elif (choiceB2 == 2):
        print("You have selected Scooter")
    else:
        print("Invalid Choice!!!❌")
        
elif (choice == 2):
    print("What type of car?")
    print("1. Sedan")
    print("2. XUV")
    
    choiceC2 = int(input("Enter your choice (1 or 2):"))
    if (choiceC2 == 1):
        print("You have selected Sedan")
    elif (choiceC2 == 2):
        print("You have selected XUV")
    else:
        print("Invalid Choice!!!❌")
        
else:
    print("Invalid Choice!!!❌")