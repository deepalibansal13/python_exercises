#from turtle import Turtle , Screen
import turtle as t
import random

timmy = t.Turtle()

distance = 30 
color_list = ["Red" , "Green" , "Blue" , "Pink" , "Indigo" , "Purple" , "Coral"]

timmy.penup()
timmy.left(90)
timmy.forward(40)
timmy.pendown()

for x in range(3,11):
    color_name = random.choice(color_list)
    timmy.color(color_name)
    for y in range(0,x):
        timmy.forward(distance)
        timmy.right(360/x)
    distance +=10


screen = t.Screen()
screen.exitonclick()