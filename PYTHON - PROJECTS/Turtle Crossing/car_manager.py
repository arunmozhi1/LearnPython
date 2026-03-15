from turtle import Turtle
import random
import time 

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
MOVE_INCREMENT = 5
LANES = [-250, -200, -150, -100, -50, 0, 50, 100, 150, 200, 250]


class CarManager:
    def __init__(self):
        self.all_cars = []
        self.level = 1

    def create_car(self):
        if random.randint(1,6) == 1:
            lane = random.choice(LANES)
            color = random.choice(COLORS)
            new_car = Turtle("square")
            new_car.shapesize(stretch_wid=1, stretch_len=2)
            new_car.color(color)
            new_car.penup()
            y_cor = lane
            x_cor = 300
            new_car.goto(x_cor, y_cor)
            self.all_cars.append(new_car)

    def move_cars(self):
        for car in self.all_cars:
            car.backward(MOVE_INCREMENT * self.level)

    def level_up(self):
        self.level += 1
    
    def detect_collision(self, player):
        for car in self.all_cars:
            if car.distance(player) < 20:
                return True
        return False
    
    def reset_cars(self):
        for car in self.all_cars:
            car.hideturtle()
            car.clear()
        self.all_cars = []
