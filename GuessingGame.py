import random
print("\n------------Guessing game----------------\n\n")
print("I have a number in my mind between 1 to 10......\nRules are simple, u just have to guess 🤔 that number....enjoy!!!\n\n")

while True:
    choice = random.choice(range(1,10))
    while True:
        num = int(input("Enter your guess between 1 - 10 : "))
        if num == choice:
            print("\n🏆🏆 GREAT U WON !!!!!!\n")
            break
        elif num < choice:
            print("\nSorry too low try again\n")
        elif num > choice and num < 10:
            print("\nSoory too high try again\n")
        elif num > 10:
            print("\nI TOLD U TO CHOOSE NUMBER BETWEEN 1 TO 10\nI DONT HAVE ALL DAY PLEASE GROW UP\n")
        else:
            print("\ninvalid number\n")

    start = int(input("If u want to play again press '1'\nif you don't want to play press '2' : "))

    if start == 1:
        print("\n😜 Nice lets play again!!\n")
    elif start == 2:
        print("\n☹️  ☹️   Bye bye.....\n")
        break




