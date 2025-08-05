from turtle import Turtle

class Player(Turtle):

    def __init__(self):
        super().__init__()
        self.shape('turtle')
        self.penup()
        self.setheading(90)
        self.goto(0,-280)

    def move_forward(self):
        if not self.ycor() > 280:
            self.forward(10)

    def move_backwards(self):
        self.setheading(270)
        if not self.ycor() < -280:
            self.forward(10)
        self.setheading(90)


    def move_right(self):
        self.setheading(0)
        if not self.xcor() > 280:
            self.forward(10)
        self.setheading(90)


    def move_left(self):
        self.setheading(180)
        if not self.xcor() < -280:
            self.forward(10)
        self.setheading(90)
