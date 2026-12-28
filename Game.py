
import random
secret_number = random.randint(1 , 20)
attempts = 0
while True:
    number =int(input("Enter your number: "))
    attempts += 1

    if secret_number > number:
        print("too low! try again")
    elif secret_number < number:
        print("too high! try again")
    else:
        print(f"congratulations! you won in {attempts} attempts")
        break