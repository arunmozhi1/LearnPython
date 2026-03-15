from turtle import Turtle, Screen
import random as rt

t = Turtle()
s = Screen()

direction = ["fd", "bk", "lt", "rt"]

def drawshape(sides):
    angle = 360 / sides
    for _ in range(sides):
        t.forward(100)
        t.left(angle)

def drawrangeofshapes(number):
    for _ in range(number):
        chooserandomcolor(255)
        drawshape(_+3)
          
def chooserandomcolor(col_range):
    s.colormode(col_range)
    t.pencolor(rt.randint(0, col_range), rt.randint(0, col_range), rt.randint(0, col_range))
    t.pensize(1)

def randomwalk(steps):
    dir = [0, 90, 180, 270]
    for _ in range(steps):
        chooserandomcolor(255)
        t.setheading(rt.choice(dir))
        t.forward(30)

t.shape("turtle")
t.color("green")
t.speed(0)
#drawrangeofshapes(int(input("Enter the number of shapes: ")))
#randomwalk(int(input("Enter the number of Random Walk Steps: ")))

def drawspirograph(size_of_gap, radius):
    for _ in range(int(360 / size_of_gap)):
        chooserandomcolor(255)
        t.circle(radius)
        t.right(size_of_gap)

# drawspirograph(5,100)

s.exitonclick()     