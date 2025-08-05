from turtle import Turtle,Screen
import random

is_race_on = False
screen = Screen()
screen.setup(width=500,height=400)
user_bet = screen.textinput(title="Make a bet",prompt="Enter a color of a your turtle: ")

colors = ['red','orange','yellow','green','blue','purple']
all_turtles = []
x=240
y=140
for color in colors:
    y = y - 40
    new_turtle = Turtle(shape='turtle')
    new_turtle.color(color)
    new_turtle.penup()
    new_turtle.goto(-x,-y)
    all_turtles.append(new_turtle)

if user_bet:
    is_race_on = True

while is_race_on:
    for turtle in all_turtles:
        random_distance = random.randint(0,10)
        turtle.forward(random_distance)
        if turtle.xcor() >= 230.00:
            is_race_on = False
            winner_color = turtle.pencolor()


if user_bet == winner_color:
    print('You Won the race: ',user_bet)
else:
    print('You lost the race, the winner is: ',winner_color)
screen.exitonclick()