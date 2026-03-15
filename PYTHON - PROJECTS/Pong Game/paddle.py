from turtle import Turtle

PADDLE_WIDTH = .5
PADDLE_HEIGHT = 3
PADDLE_SPEED = 20

class Paddle(Turtle):
    def __init__(self,position,color):
        super().__init__()
        self.shape("square")
        self.color(color)
        self.shapesize(stretch_len=PADDLE_WIDTH, stretch_wid=PADDLE_HEIGHT)
        self.penup()
        self.goto(position)
        self.showturtle()

    def start_move_up(self):
        self.move_up(True)

    def stop_move_up(self):
        self.move_up(False)

    def start_move_down(self):
        self.move_down(True)

    def stop_move_down(self):
        self.move_down(False)

    def move_up(self, is_moving_up):
        if is_moving_up and self.ycor() < 300:
            self.sety(self.ycor() + PADDLE_SPEED)

    def move_down(self, is_moving_down):
        if is_moving_down and self.ycor() > -300:
            self.sety(self.ycor() - PADDLE_SPEED)
