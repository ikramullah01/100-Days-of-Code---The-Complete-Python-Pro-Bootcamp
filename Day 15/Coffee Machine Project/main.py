MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "money": 0,
}

def report():
    print(f"Water: {resources['water']}ml")
    print(f"Milk: {resources['milk']}ml")
    print(f"Coffee: {resources['coffee']}ml")
    print(f"Money: ${resources['money']}")


def verify_resources(coffee):
    """Verify if there are enough resources to make the coffee"""
    enough = False
    if coffee["ingredients"]["water"] > resources["water"]:
        print("Sorry there is not enough water")
    elif "milk" in coffee["ingredients"] and coffee["ingredients"]["milk"] > resources["milk"]:
        print("sorry there is not enough milk")
    elif coffee["ingredients"]["coffee"] > resources["coffee"]:
        print("sorry there is not enough coffee")
    else:
        enough = True
    return enough


def process_payment(coffee):
    print("Please insert coins.")
    quarters = int(input("how many quarters?: "))
    dime = int(input("how many dime?: "))
    nickles = int(input("how many nickles?: "))
    pennies = int(input("how many pennies?: "))
    total = (quarters * 0.25) + (dime * 0.10) + (nickles * 0.05) + (pennies * 0.01)
    cost = coffee["cost"]
    if cost > total:
        print("Sorry that's not enough money. Money Refunded.")
        return False
    else:
        print(f"Here is ${round(total - cost,2)} in change.")
        return True


def update_resources(coffee):
    global resources
    resources["water"] = resources["water"] - coffee["ingredients"]["water"]
    resources["coffee"] = resources["coffee"] - coffee["ingredients"]["coffee"]
    if "milk" in coffee["ingredients"]:
        resources["milk"] = resources["milk"] - coffee["ingredients"]["milk"]
    resources["money"] = resources["money"] + coffee["cost"]


def make_coffee(coffee_type):
    coffee = MENU[coffee_type]
    if verify_resources(coffee):
        if process_payment(coffee):
            print(f"Here is your {coffee_type}! Enjoy")
            update_resources(coffee)

serving_coffee = True
while serving_coffee:
    user_input = input("What would you like? (espresso/latte/cappuccino): ").lower()
    if user_input == 'report':
        report()
    elif user_input == 'espresso' or user_input == 'latte' or user_input == 'cappuccino':
        make_coffee(user_input)
    elif user_input == 'off':
        print("Coffee machine shutdown!")
        serving_coffee = False
    else:
        print("Wrong Input, Please Try Again!")
