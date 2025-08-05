from turtle import Turtle

class Gameover(Turtle):
    def __init__(self):
        super().__init__()
        self.color('white')
        self.penup()
        self.write(f"Game Over.", align="center", font=('Arial', 12, 'normal'))
        self.hideturtle()







