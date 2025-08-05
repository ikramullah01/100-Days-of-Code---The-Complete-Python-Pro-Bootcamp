# import turtle
# import prettytable
#
#
# timmy = turtle.Turtle()
# my_screen = turtle.Screen()
# timmy.shape("turtle")
# timmy.color("red","green")
# timmy.forward(100)
# timmy.left(120)
# timmy.forward(100)
# timmy.left(120)
# timmy.forward(100)
# timmy.left(60)
# timmy.forward(100)
# timmy.left(120)
# timmy.forward(100)
# print(my_screen.canvheight)
# print(timmy)
# my_screen.exitonclick()

from prettytable import PrettyTable
table = PrettyTable()
table.add_column("Friends",["Faisal","Abbas","Ali"])
table.add_column("Location",["Sharjah","Satwa","Garden"])
table.add_row(["Waqas","IMPZ"])
table.align = "l"
print(table)