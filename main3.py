print("Select your ride")
print("1. Bike")
print("2. Car")

choice = int(input("Enter your choice: "))

if(choice == 1 ):
    print("What type of bike? ")
    print("Racing Bike\n")
    print("Scoter\n")

    choice2=int(input("Enter you choice2: "))
    if choice2==1:
        print("You have selected Racing Bike")
    else:
        print("You have selected scooter")

elif(choice == 2):
    print("what type of car?")
    print("1.BMW")
    print("2.Lambogini")
    choice3=int(input("enter your choice3: "))

    if choice3==1:
        print("you have selected BMW")
    else:
        print("You have selected Lambogini")

else:
    print("Wrong choice!")