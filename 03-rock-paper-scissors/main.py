import random

r = "🪨"
p = "📄"
s = "✂️" 

elements = [r, p, s]


while True:
    comp_choice = random.choice(elements)
    user_choice = input("Rock, paper or scissors? (r/p/s): ")
    if user_choice != "r" and user_choice != "p" and user_choice != "s":
        print("Input is Invalid")
        continue

    if user_choice == "r":
        user_choice = "🪨"
    if user_choice == "s":
        user_choice = "✂️"
    if user_choice == "p":
        user_choice = "📄"

    print(f"You chose {user_choice}")
    print(f"Computer chose {comp_choice}")

    if user_choice == comp_choice:
        print("It's a draw!")

    if user_choice != comp_choice:

        if user_choice == r and comp_choice == p:
            print("You lose")

        elif user_choice == p and comp_choice == s:
            print("You lose")

        elif user_choice == s and comp_choice == r:
            print("You lose")

        elif ((user_choice == r and comp_choice == s) or 
              (user_choice == p and comp_choice == r) or 
              (user_choice == s and comp_choice == p)):
            print("YOU WON!")

    another_trial = input("Continue? (y/n): ")
    if another_trial == "y":
        continue
    else:
        break
          
