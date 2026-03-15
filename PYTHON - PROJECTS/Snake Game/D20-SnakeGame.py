from turtle import Screen
import time
import SnakeFood as sf
import snake as sn
import Scoreboard as sc

ALIGNMENT = "center"
FONT = ("Courier", 24, "bold")

def exit_game():
    pass
    # global g
    # game_is_on = False

s = Screen()
s.setup(width=600, height=600)
s.bgcolor("black")
s.title("SNAKY-BOOKY")
s.listen()
s.tracer(0)
sb = sc.Scoreboard()

snake = sn.Snake()
food = sf.Food()
s.onkeypress(fun=snake.move_up, key="Up")
s.onkeypress(fun=snake.move_down, key="Down")
s.onkeypress(fun=snake.move_left, key="Left")
s.onkeypress(fun=snake.move_right, key="Right")
# s.onkey(fun=exit_game, key="Space")


game_is_on = True
while game_is_on:
    s.update()
    time.sleep(0.1)
    snake.move()
    if snake.consume_food(food):
        snake.extend()
        sb.increase_score()
        food.refresh()
    elif snake.detect_collision():
        snake.reset()
        sb.reset()

s.exitonclick()
