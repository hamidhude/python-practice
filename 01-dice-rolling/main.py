import random

lst = []
num_roll = input("How many dice would you like to roll? (whole number): ")
try:
    print(int(num_roll))
except ValueError:
    print("Invalid Input")
else:
    if int(num_roll) <= 0:
        print("Invalid Input")
    else:
        count = 1
        remaining_rolls = 1
        while remaining_rolls <= int(num_roll):
            lst.append(random.randint(1, 6))
            remaining_rolls += 1
        print(lst)
        print(f"You have had {count} dice roll rounds by now")
        roll_option = input("Roll the Dice? (y/n): ")
        while roll_option ==  "y":
            lst = []
            remaining_rolls = 1
            while remaining_rolls <= int(num_roll):
                lst.append(random.randint(1, 6))
                remaining_rolls += 1
            print(lst)
            count += 1
            print(f"You have had {count} dice roll rounds by now")
            roll_option = input("Roll the Dice? (y/n): ")
        if roll_option == "n":
            print("bye:)") 
        else:
            print("Invalid Input")
