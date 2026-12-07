from turtle import Turtle , Screen

timmy = Turtle()
screen = Screen()

def move_forward():
    timmy.forward(20)

def move_backward():
    timmy.backward(20)

def move_clockwise():
    timmy.right(10)

def move_anticlockwise():
    timmy.left(10)

def clear_screen():
    timmy.clear()
    timmy.penup()
    timmy.home()
    timmy.pendown()

screen.listen()
screen.onkey(key="w",fun=move_forward)
screen.onkey(key="s",fun=move_backward)
screen.onkey(key="a",fun=move_clockwise)
screen.onkey(key="d",fun=move_anticlockwise)
screen.onkey(key="c",fun=clear_screen)
screen.exitonclick()