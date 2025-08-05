from turtle import Turtle

class Marker(Turtle):

    def __init__(self):
        super().__init__()
        self.color("black")
        self.hideturtle()
        self.penup()


    def write_name(self,state,x,y):
        self.goto(x,y)
        self.write(state,align="center",font=("Arial",10,"normal"))