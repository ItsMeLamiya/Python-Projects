import random

print("Welcome to number guessing game")
num=random.randint(0,100)
while True:
    guess=int(input("enter the guess"))
    if guess==num:
        print(f"Congratulations!!!! You've guessed right!! The number is {num}")
        break
    elif guess<num+5 and guess>num-5:
        print("Very Hot")
    elif guess<num+10 and guess>num-10:
        print("Hot")
    else:
        print("Cold")