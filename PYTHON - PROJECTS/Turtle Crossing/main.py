import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600
SCREEN_COLOR = "black"

screen = Screen()
screen.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
screen.bgcolor(SCREEN_COLOR)
screen.tracer(0)

player = Player()
cars = CarManager()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player.move_turtle, "Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    scoreboard.update_score()
    cars.create_car()
    cars.move_cars()
    if cars.detect_collision(player):
        game_is_on = False
    if player.ycor() > 280:
        player.goto(0, -280)
        cars.reset_cars()
        cars.level_up()
        scoreboard.increase_score()
        
if not game_is_on:
    cars.reset_cars()
    scoreboard.game_over()

screen.exitonclick()
