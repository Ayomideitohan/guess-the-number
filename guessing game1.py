import random
print("----------WELCOME TO THIS GUESSING GAME---------")
while True:
    option = input("Do you want to continue(yes/no): ").lower()
    can = ()
    trials = 0


    if option == "yes":
        while True:
            choice = input("What range of number do u want to guess from: ").strip()
            try:
                user = int(choice)
                ran = random.randint(1,user)
                break
            except ValueError:
                    print("pls enter a number")


        while True:
            num = input("Enter the number: ").strip()
            try:
                num = int(num)
                if num > user:
                    print(f"Your answer must be between the range of 0 and {user}")
                    trials += 1
                elif num > ran:
                    print("Wrong😪")
                    print(f"{num} is bigger than the number ")
                    trials += 1
                elif num < ran:
                    print("Wrong😪")
                    print(f"{num} is smaller than the number")
                    trials += 1
                else:
                    print("Correct🤗🤗")
                    trials += 1
                    break
            except ValueError:
                    print("pls enter a number")


        print(f"Number of guesses: {trials}")

    elif option == "no":
        quit()
    else:
        print("Pls enter the correct input")
