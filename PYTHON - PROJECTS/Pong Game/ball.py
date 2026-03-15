from turtle import Turtle

X_MOVE = 10
Y_MOVE = 10

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("yellow")
        self.penup()
        self.showturtle()
        self.x_move = X_MOVE
        self.y_move = Y_MOVE
        self.reset_position()

    def move(self): 
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

    def bounce_y(self):
        self.y_move *= -1

    def bounce_x(self):
        self.x_move *= -1
        # self.move_speed *= .1
    
    def reset_position(self):
        self.goto(0,0)
        #self.move_speed = MOVEMENT_SPEED

    def bounce_y(self):
        self.y_move *= -1

    def wall_hit(self):
        return self.ycor() > 300 or self.ycor() < -300
    
    def paddle_hit(self, l_paddle, r_paddle):
        # Check if reasonably close to the paddle and past a certain x-coordinate line
        hit_right = self.distance(r_paddle) < 50 and self.xcor() > 600
        hit_left = self.distance(l_paddle) < 50 and self.xcor() < -610
        return hit_right or hit_left