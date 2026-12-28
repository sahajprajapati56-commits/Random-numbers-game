import random

num = random.randint(1, 100)

print("----------Welcome to Python Number Guessing Game----------")
print("          Please guess a number between 1 and 100\n")

active = True
count = 1
while active:

    user_num = input("Your Guess : ")

    if user_num.isdigit():
        if int(user_num) < 1 or int(user_num) > 100:
            print(f"{user_num} is not in range. Please guess a number between 1 to 100\n")
        elif int(user_num) < num:
            print("Too low\nTry Again!\n")
        elif int(user_num) > num:
            print("Too high\nTry Again!\n")
        else:
            print("YOU WON")
            print(f"Yes the number was {user_num}")
            print("Number of guesses : ", count)
            break

        count += 1
    else:
        print(f"{user_num} is NOT VALID")
        print("Please enter a valid integer\n")
    
