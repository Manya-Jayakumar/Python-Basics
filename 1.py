import random

secret = random.randint(1, 20)

print("Welcome to the Guessing Game!")
print("Guess a number between 1 and 20")

guess = int(input("Enter your guess: "))

if guess == secret:
    print("🎉 Correct! You won!")
elif guess < secret:
    print("Too low! Try a higher number.")
else:
    print("Too high! Try a lower number.")

print("The secret number was:", secret)