import turtle
import random as r

class Food(turtle.Turtle):
    def __init__(self):
        super().__init__(shape="circle")
        self.color("red")
        self.penup()
        self.refresh()
        self.shapesize(stretch_len=0.5, stretch_wid=0.5)
        
    def refresh(self):
        self.goto(r.randrange(-280, 280, 20), r.randrange(-280, 280, 20))
