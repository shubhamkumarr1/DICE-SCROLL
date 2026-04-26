import random
while True:
    print("1. Roll the dice")
    print("2. Exit")
    user = int(input("If you want to play choose 1, otherwise choose 2: "))
    if user == 1:
        num = random.randint(1, 6)
        print("After dice roll, you got:", num)
    elif user == 2:
        print("Thank you for playing.. Have a nice day!")
        break
    else:
        print("Invalid choice")