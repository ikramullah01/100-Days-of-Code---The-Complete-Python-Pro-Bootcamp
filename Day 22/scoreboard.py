from turtle import Turtle

class Scoreboard(Turtle):

    def __init__(self,position):
        super().__init__()
        self.score = 0
        self.color('white')
        self.penup()
        self.goto(position)
        self.hideturtle()
        self.write(self.score,align='center',font=("Arial",80,"normal"))

    def increase_score(self):
        self.score += 1
        self.clear()
        self.write(self.score,align='center',font=("Arial",80,"normal"))