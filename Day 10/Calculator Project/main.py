from art import logo

print(logo)

def add(n1, n2):
    return n1 + n2


def subtract(n1, n2):
    return n1 - n2


def multiply(n1, n2):
    return n1 * n2


def divide(n1, n2):
    return n1 / n2

operations_list = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}
first_number = float(input("What's the first number?:"))
continue_operation = True
while continue_operation:
    for symbol in operations_list:
        print(symbol)
    operation = input("Pick an operation:")
    second_number = float(input("What's the second number?:"))
    result = operations_list[operation](first_number,second_number)
    print(f"{first_number} {operation} {second_number} = {result}")
    should_continue = input(f"Type 'y' to continue calculating with {result}, or type 'n' to start a new calculation:").lower()
    if should_continue == 'n':
        # first_number = result
        continue_operation = False
    else:
        first_number = result
