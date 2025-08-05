import random
rock = '''
     rock
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
     paper
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    scissors
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
user_choice = int(input("What do you choose? Type 0 for rock, 1 for paper or 2 for scissors.\n"))
computer_choice = random.randint(0,2)

rules = [rock,paper,scissors]

if user_choice > 2 or user_choice < 0:
    print("You typed an invalid number")
else:
    print(rules[user_choice])
    print("Computer chose:\n" + rules[computer_choice])

if user_choice ==  computer_choice:
    print("It's a draw!")
elif user_choice == 0 and computer_choice == 2:
    print("You win!")
elif user_choice == 2 and computer_choice == 1:
    print("You win!")
elif user_choice == 1 and computer_choice == 0:
    print("You win!")
else:
    print("You lose!")

