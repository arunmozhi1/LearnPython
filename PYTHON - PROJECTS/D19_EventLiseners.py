import turtle as tur
import random as r

t = tur.Turtle()
s = tur.Screen()


s.listen()

def move_forward():
    t.forward(10)   

def move_backward():
    t.backward(10)
def move_left():
    t.left(10)
def move_right():
    t.right(10)
def clear_screen():
    s.clearscreen()

s.onkey(move_forward, "w")
s.onkey(move_backward, "s")
s.onkey(move_left, "a")
s.onkey(move_right, "d")
s.onkey(clear_screen, "c")

s.exitonclick() 


