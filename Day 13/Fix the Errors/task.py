try:
    age = int(input("How old are you?"))
except ValueError:
    age = int(input("Enter an integer value for the age: "))
if age > 18:
    print(f"You can drive at age {age}.")
