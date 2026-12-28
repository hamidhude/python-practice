import random

answer1 = "Too low! Try again: "
answer2 = "Too high! Try again: "
answer4 = "This is Invalid! Try again: "

min_n = input(" Give me your min Value: ")
min_n = int(min_n)
max_n = input(" Give me your max Value: ")
max_n = int(max_n)
Random_number=random.randint(min_n, max_n)

total_attempts = 0

while True:
    Guess = input(f"Guess the number (between {min_n} and {max_n}): ")
    try:
        Guess = int(Guess)
        break
    except ValueError:
        print("This is not a number! Try again: ")
while Guess != Random_number:
    if Guess<min_n or Guess>max_n:
        total_attempts+=1
        Guess = input(answer4)
        Guess = int(Guess)
    elif Guess < Random_number:
        total_attempts+=1
        Guess = input(answer1)
        Guess = int(Guess)
    elif Guess > Random_number:
        total_attempts+=1
        Guess = input(answer2)
        Guess = int(Guess)
    else:
        total_attempts+=1
        Guess = input(answer4)
        Guess = int(Guess)
if Guess == Random_number:
    total_attempts+=1
    print(f"Congractulations! you guessed the number in {total_attempts} attempts.")

    
        


