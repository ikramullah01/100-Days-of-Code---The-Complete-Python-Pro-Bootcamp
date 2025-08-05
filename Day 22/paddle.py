from turtle import Turtle

class Paddle(Turtle):
    def __init__(self,position):
        super().__init__()
        self.shape('square')
        self.color('white')
        self.penup()
        self.goto(position)
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.upper_limit = 260

    def up(self):
        new_y = self.ycor() + 20
        if new_y > self.upper_limit:
            new_y = self.upper_limit
        self.goto(self.xcor(), new_y )


    def down(self):
        new_y = self.ycor() - 20
        if new_y < -self.upper_limit:
            new_y = -self.upper_limit
        self.goto(self.xcor(), new_y)

