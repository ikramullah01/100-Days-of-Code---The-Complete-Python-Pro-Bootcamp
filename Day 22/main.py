from turtle import Screen, Turtle
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

screen = Screen()
screen.setup(width=800,height=600)
screen.bgcolor('black')
screen.title("Pong")
screen.tracer(0)
screen.listen()

r_paddle = Paddle((350,0))
r_score = Scoreboard((200,180))
l_paddle = Paddle((-350,0))
l_score = Scoreboard((-200,180))
ball = Ball()


screen.onkeypress(r_paddle.up,"Up")
screen.onkeypress(r_paddle.down,"Down")

screen.onkeypress(l_paddle.up,"w")
screen.onkeypress(l_paddle.down,"s")

is_game_on = True

while is_game_on:
    ball.move()
    screen.update()
    time.sleep(ball.move_speed)

    # Detect collision with upper and lower walls
    if ball.ycor() >= 280 or ball.ycor() <= -280:
        ball.bounce('walls')

    # Detect collision with paddles
    if ball.distance(r_paddle) < 50 and ball.xcor() >= 320 or ball.distance(l_paddle) < 50 and ball.xcor() <= -320 :
        ball.bounce('paddles')

    # Left player scored when ball pass by right
    if ball.xcor() > 380:
        ball.reset_position()
        l_score.increase_score()

    # Right player scored when ball pass by left
    if ball.xcor() < -380:
        ball.reset_position()
        r_score.increase_score()



screen.exitonclick()