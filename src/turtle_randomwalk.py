#from turtle import Turtle , Screen
import turtle as t
import random

timmy = t.Turtle()

screen = t.Screen()
screen.colormode(255)
color_list = ["Red" , "Green" , "Blue" , "Pink" , "Indigo" , "Purple" , "Coral"]
angle = ["right" , "left"]
direction = ["forward" , "backward"]
degrees = [0, 90, 180]

timmy.pensize(5)
timmy.speed(5)

def random_color ():
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    random_col = (r ,g , b)
    return random_col

for x in range(0,500):
    timmy.color(random_color())    
    if random.choice(angle).upper() == 'RIGHT':
        timmy.right(random.choice(degrees))
    if random.choice(angle).upper() == 'LEFT':
        timmy.left(random.choice(degrees))
    if random.choice(direction) == 'forward':
        timmy.forward(random.randint(10,50))    
    if random.choice(direction) == 'backward':
        timmy.backward(random.randint(10,50))


screen.exitonclick()