#from turtle import Turtle , Screen
import turtle as t
import random

timmy = t.Turtle()

screen = t.Screen()
screen.colormode(255)

timmy.pensize(1)
timmy.shape('circle')
#timmy.speed('fastest')

def random_color ():
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    random_col = (r ,g , b)
    return random_col

for x in range(0,500):
    timmy.color(random_color()) 
    timmy.dot(5)
    timmy.penup()   
    timmy.forward(50)
    timmy.pendown()


screen.exitonclick()