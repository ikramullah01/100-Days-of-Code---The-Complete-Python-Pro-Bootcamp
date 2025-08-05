import random

def deal_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = random.choice(cards)
    return card


def calculate_score(cards):
    if len(cards) == 2 and sum(cards) == 21:
        score = 0
    elif sum(cards) > 21:
        for index in range(len(cards)):
            if cards[index] == 11:
                cards.remove(11)
                cards.append(1)
        score = sum(cards)
    else:
        score = sum(cards)
    return score


def compare(u_score, c_score):
    if u_score == c_score:
        return "DRAW"
    elif c_score == 0:
        return "You lose!"
    elif u_score == 0:
        return "You win!"
    elif u_score > 21:
        return "You lose!"
    elif c_score > 21:
        return "You win!"
    elif u_score > c_score:
        return "You win!"
    else:
        return "You lose!"

user_cards = []
computer_cards = []
user_score = -1
computer_score = -1

for _ in range(2):
    user_cards.append(deal_card())
    computer_cards.append(deal_card())

is_game_ended = False
while not is_game_ended:
    print(f"\nYour cards: {user_cards}, current score: {sum(user_cards)}")
    print(f"Computer's first card: {computer_cards[0]}")
    user_score = calculate_score(user_cards)
    computer_score = calculate_score(computer_cards)
    if user_score == 0 or computer_score == 0 or user_score > 21 :
        is_game_ended = True
    else:
        play = input("Type 'y' to get another card, type 'n' to pass:").lower()
        if play == 'y':
            user_cards.append(deal_card())
        else:
            is_game_ended = True

while computer_score != 0 and computer_score < 17:
    computer_cards.append(deal_card())
    computer_score = calculate_score(computer_cards)


result = compare(user_score,computer_score)
print(f"computer cards {computer_cards}")
print(result)
