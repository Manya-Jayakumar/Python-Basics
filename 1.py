import random
secret = random.randit(1,20)
print("Welcome")
print("Guess number")
guess = int(input("Enter your guess"))
if guess == secret:
    print("Correct!You won!")