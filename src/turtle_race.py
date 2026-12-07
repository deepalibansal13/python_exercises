from turtle import Turtle , Screen
import random

screen = Screen()
screen.setup(width=500, height=400)
user_input = screen.textinput(title=" Which color turtle do you think will win? ", prompt="Enter a color: ")

color_list = ["red" , "green" , "orange" , "blue"]

def Initialize_turtle(color_list):
    turtle_list = []
    y_axis = 0
    
    for x in color_list:
        timmy = Turtle()
        timmy.shape("turtle")
        timmy.color(x)
        timmy.penup()
        timmy.goto(-230,y_axis)
        turtle_list.append(timmy)
        y_axis += 30

    return turtle_list
                    
init_turtle_list = Initialize_turtle(color_list)


race_is_on = False

if color_list.index(user_input.lower()) >= 0 :
    race_is_on = True

winner = ""
while race_is_on:
    
    for x in init_turtle_list:
        random_distance = random.randint(0,10)
        x.forward(random_distance)
        if x.xcor() > 230:
            z = x.color()
            winner = z[0]
            race_is_on = False

if user_input.upper() == winner.upper():
    print(f" your tutle {user_input} wins the race!!")
else:
    print(f" Too bad turtle {winner} wins the race!! ")

screen.exitonclick()