from art import logo

print(logo)

continue_bidding = True
bid_dict = {}
while continue_bidding:
    # TODO-1: Ask the user for input
    name  = input("What is your name?:")
    bid = int(input("What is your bid?: $"))

    # TODO-2: Save data into dictionary {name: price}
    bid_dict[name] = bid
    # TODO-3: Whether if new bids need to be added
    should_continue = input("Are there any other bidders? Type 'yes or 'no'.\n").lower()

    if should_continue == "no":
        continue_bidding = False

    print("\n" * 100)
# TODO-4: Compare bids in dictionary
highest_bid = 0
winner = ""
for bidder in bid_dict:
    if highest_bid < bid_dict[bidder]:
        highest_bid = bid_dict[bidder]
        winner = bidder

print(f"The winner is {winner} with a bid of ${highest_bid}")


