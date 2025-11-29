import random

print("WELCOME TO THE NUMBER GUESSING GAME\n You have 7 chances to guess the number\n Let's start the game")
low=int(input("enter the lower bound"))
high=int(input("enter the upper bound"))
print(f"\n You have 7 chances to guess the number between {low} and {high} ")
num=random.randint(low,high)
ch=7
gc=0
while gc<ch:
    gc+=1
    guess=int(input("Enter your guess"))
    if guess==num:
        print(f"Congratulations!!!! You've guessed right!! The number is {num}. You have guessed it in {gc} attempts")
        break
    elif gc>=ch and guess!=num:
        print(f"Sorry!! The number was {num}, Better luck next time")
    elif guess<num:
        print("Too low, Try a higher number")
    elif guess>num:
        print("Too high, Try a lower number")
    else:
        print("Invalid")

    


