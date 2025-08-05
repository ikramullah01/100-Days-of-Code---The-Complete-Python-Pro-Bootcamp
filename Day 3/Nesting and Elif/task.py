print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0

if height >= 120:
    age = int(input("What is your age?"))
    if age <= 12:
        bill = 5
        print("Child ticket 5$")
    elif age <= 18:
        bill = 7
        print("Youth ticket 7$")
    else:
        bill = 12
        print("Adult ticket 12$")

    wants_photos = input("Do you want Photos? press y for Yes or n for No:")
    if wants_photos == "y":
        bill += 3

    print(f"Your final bill is ${bill}")
else:
    print("Sorry you have to grow taller before you can ride.")
