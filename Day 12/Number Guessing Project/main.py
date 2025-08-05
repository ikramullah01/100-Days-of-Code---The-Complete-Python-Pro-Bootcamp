from art import logo
import random


def guessing_game():
    print(logo)
    number = random.randint(1,100)
    print("Welcome to the number guessing game:")
    print("I'm thinking of a number between 1 and 100")
    difficulty = input("Choose a difficulty. Type 'easy' or 'hard'.").lower()
    if difficulty == 'easy':
        attempts = 10
    else:
        attempts = 5

    guessed_correct = False
    while attempts > 0:
        print(f"You have {attempts} attempts remaining to guess the number.")
        guess = int(input("Make a guess: "))
        if guess == number:
            print("That's correct, you win!")
            attempts = 0
            guessed_correct = True
        elif guess > number:
            print("Too high.\nGuess again.")
            attempts -= 1
        else:
            print("Too low.\nGuess again.")
            attempts -= 1
    if not guessed_correct:
        print("You've run out of guesses. Refresh the page to run again.")


continue_game = True
while continue_game:
    play_game = input("\nDo you want to play a guessing game? Type 'y' or 'n': ").lower()
    print("\n"*20)
    if play_game == 'y':
        guessing_game()
    else:
        continue_game = False