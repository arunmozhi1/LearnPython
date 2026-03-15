import turtle
INITIAL_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
class Snake:
    def __init__(self):
        self.snake = []
        for pos in INITIAL_POSITIONS:
            self.add_segment(pos)
        self.head = self.snake[0]

    def add_segment(self, position):
        seg = turtle.Turtle("square")
        seg.color("yellow")
        seg.penup()
        seg.goto(position)
        self.snake.append(seg)
        
    def extend(self):
        self.add_segment(self.snake[-1].position())

    def move(self):
        for seg in range(len(self.snake)-1, 0, -1):
            new_x = self.snake[seg-1].xcor()
            new_y = self.snake[seg-1].ycor()
            self.snake[seg].goto(new_x, new_y)
        self.come_back()
        self.head.fd(20)

    def move_up(self):
        if self.head.heading() != 270:
            self.head.setheading(90)

    def move_down(self):
        if self.head.heading() != 90:
            self.head.setheading(270)

    def move_left(self):
        if self.head.heading() != 0:
            self.head.setheading(180)

    def move_right(self):
        if self.head.heading() != 180:
            self.head.setheading(0)

    def come_back(self):
        if self.head.xcor() > 300:
            self.head.teleport(-300)
        elif self.head.ycor() > 300:
            self.head.teleport(y=-300)
        elif self.head.xcor() < -300:
            self.head.teleport(300)
        elif self.head.ycor() < -300:
            self.head.teleport(y=300)
    
    def consume_food(self, food):
        if self.head.distance(food.pos()) < 15:
            return True
        return False
    
    def detect_collision(self):
        for segment in self.snake[1:]:
            if self.head.distance(segment) < 10:
                return True
        return False
    
    def reset(self):
        for seg in self.snake:
            seg.hideturtle()
        self.snake.clear()
        self.__init__()