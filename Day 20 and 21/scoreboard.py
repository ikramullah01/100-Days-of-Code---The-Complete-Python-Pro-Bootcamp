from turtle import Turtle
import random

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.print_score()


    def print_score(self):
        self.color('white')
        self.penup()
        self.goto(0, 270)
        self.write(f"Score = {self.score}", align="center", font=('Arial', 10, 'normal'))
        self.hideturtle()

    def increase(self):
        self.clear()
        self.score += 1
        self.print_score()





