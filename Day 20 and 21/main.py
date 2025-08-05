from turtle import Screen
import time
from snake import Snake
from food import Food
from scoreboard import Scoreboard
from gameover import Gameover

WALL_COORDINATES = 290

screen = Screen()
screen.setup(width=600,height=600)
screen.bgcolor("black")
screen.title("Snake Game: ")
screen.tracer(0)


snake = Snake()
food = Food()
score_board = Scoreboard()

screen.listen()
screen.onkey(fun=snake.up, key='Up')
screen.onkey(fun=snake.left, key='Left')
screen.onkey(fun=snake.right, key='Right')
screen.onkey(fun=snake.down, key='Down')


is_game_on = True
while is_game_on:
    screen.update()
    time.sleep(0.1)
    snake.move()

    # Detect collision with food
    if snake.head.distance(food) < 15:
        food.refresh()
        snake.grow()
        screen.title("Snake Game:")
        score_board.increase()

    # Detect collision with walls
    if snake.head.xcor() > WALL_COORDINATES or snake.head.xcor() < -WALL_COORDINATES or snake.head.ycor() > WALL_COORDINATES or snake.head.ycor() < -WALL_COORDINATES:
        is_game_on = False
        game_over = Gameover()

    # Detect collision with tail
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            is_game_on = False
            game_over = Gameover()

screen.exitonclick()















screen.exitonclick()