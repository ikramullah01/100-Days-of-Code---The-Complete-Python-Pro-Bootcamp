from turtle import Turtle, Screen

tim = Turtle()
tom = Turtle()
screen = Screen()

def move_forward():
    tim.forward(50)

def move_upwards():
    tim.setheading(90)
    tim.forward(50)

def move_left():
    tim.left(10)

def move_right():
    tim.right(10)

def clear():
    tim.clear()
    tim.penup()
    tim.home()
    tim.pendown()

tom.goto(100,100)
screen.listen()
screen.onkey(fun=move_forward,key='space')
screen.onkey(fun=move_upwards,key='Up')
screen.onkey(fun=clear,key='c')
screen.onkey(fun=move_left,key='Left')
screen.onkey(fun=move_right,key='Right')

screen.exitonclick()