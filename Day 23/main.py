from turtle import Screen
from player import Player
from level import Level
from car import Car
import time

screen = Screen()
screen.setup(600,600)
screen.tracer(0)
screen.listen()

player = Player()
level = Level()
car = Car()

screen.onkeypress(player.move_forward,"Up")
screen.onkeypress(player.move_backwards,"Down")
screen.onkeypress(player.move_right,"Right")
screen.onkeypress(player.move_left,"Left")
screen.update()

is_game_on = True

sleep = 0.1
while is_game_on:
    time.sleep(sleep)
    screen.update()
    car.new_car()
    car.move_cars()


    if player.ycor() > 280:
        player.goto(0,-280)
        level.level_up()
        sleep *= 0.9

    for c in car.cars:
        if player.distance(c) < 15:
            is_game_on = False
            level.game_over()
            print('touched')

screen.exitonclick()