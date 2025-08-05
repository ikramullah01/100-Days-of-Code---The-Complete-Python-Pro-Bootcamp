import turtle
from turtle import Turtle, Screen
import random

screen = Screen()
# screen.setworldcoordinates(-5,-1,5,0.5)
timmy = Turtle()
turtle.colormode(255)
colours = ['violet','red','green','blue','cyan','yellow','orange','black','grey','pink','brown']
directions = [0,90,180,270]

def random_color():
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    return r,g,b

print(random_color())

timmy.speed("fastest")
for _ in range(int(360/5)):
    timmy.circle(150)
    current = timmy.heading()
    timmy.setheading(current+5)
    #timmy.forward(30)
    timmy.color(random_color())
   #timmy.setheading(random.choice(directions))


screen.exitonclick()