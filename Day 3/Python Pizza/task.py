print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")

S_price = 15
M_price = 20
L_price = 25
bill = 0

if size == "S":
    bill = S_price
elif size == "M":
    bill = M_price
else:
    bill = L_price

if pepperoni == "Y" and size == "S":
    bill += 2
elif pepperoni == "Y":
    bill += 3

if extra_cheese == "Y":
    bill += 1


print(f"Your final bill is: ${bill}.")
