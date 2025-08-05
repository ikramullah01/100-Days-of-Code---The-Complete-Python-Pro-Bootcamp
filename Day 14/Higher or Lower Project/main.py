from game_data import data
import art
import random

def generate_index():
    return random.choice(data)


def check_answer(first_option,second_option,u_answer):
    if first_option['follower_count'] > second_option['follower_count']:
        return u_answer == 'a'
    else:
        return u_answer == 'b'




account_a = generate_index()
is_correct = True
score = 0

while is_correct:
    print(art.logo)
    account_b = generate_index()
    while account_b == account_a:
        account_b = generate_index()
    if score != 0:
        print(f"You're right! Current Score: {score}")
    print(f"Compare A: {account_a['follower_count']},{account_a['name']}, {account_a['description']}, from {account_a['country']}.")
    print(art.vs)
    print(f"Compare B: {account_b['follower_count']},{account_b['name']}, {account_b['description']}, from {account_b['country']}.")
    answer = input("Who has more followers? Type 'A' or 'B': ").lower()
    is_correct = check_answer(account_a,account_b,answer)
    if is_correct:
        score += 1
        account_a = account_b
    print("\n"*20)

print(art.logo)
print(f"Sorry, that's wrong. Final score: {score}")