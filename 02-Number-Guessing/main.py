import random

too_low_message = "Too low! Try again: "
too_high_message = "Too high! Try again: "
invalid_input_message = "This is Invalid! Try again: "

while True:
    min_number = input("Give me your min Value: ")
    max_number = input("Give me your max Value: ")

    try:
        min_number = int(min_number)
        max_number = int(max_number)
        if min_number >= max_number:
            print("The minimum must be less than the maximum. Try again.")
            continue
        secret_number = random.randint(min_number, max_number)
        break
    except ValueError:
        print("This is not a number! Try again: ")

total_attempts = 0

while True:
    guess = input(f"Guess the number (between {min_number} and {max_number}): ")
    total_attempts += 1
    try:
        guess = int(guess)
    except ValueError:
        print("This is not a number! Try again: ")
        continue
    if guess < min_number or guess > max_number:
        print(invalid_input_message)
    elif guess < secret_number:
        print(too_low_message)
    elif guess > secret_number:
        print(too_high_message)
    else:
        break
if guess == secret_number:
    print(f"Congratulations! you guessed the number in {total_attempts} attempt.")

