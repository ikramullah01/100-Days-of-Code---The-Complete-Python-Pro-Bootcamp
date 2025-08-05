from turtle import Turtle
import random

class Car:

    def __init__(self):
        # super().__init__()
        self.colors = ['red', 'orange', 'yellow', 'green', 'blue', 'purple', 'pink', 'cyan', 'teal', 'lime', 'indigo', 'brown', 'gold', 'violet', 'magenta', 'turquoise', 'coral', 'salmon', 'maroon', 'navy']
        self.cars = []
        self.new_car()


    def new_car(self):
        if random.randint(1,6) == 1:
            car = Turtle("square")
            car.shapesize(stretch_wid=1,stretch_len=2)
            car.color(random.choice(self.colors))
            car.setheading(180)
            car.penup()
            x_cor = 280
            y_cor = random.randint(-260,260)
            car.goto(x_cor,y_cor)
            self.cars.append(car)


    def move_cars(self):
        for car in self.cars:
            car.forward(random.randint(5,15))

        # self.new_car()
