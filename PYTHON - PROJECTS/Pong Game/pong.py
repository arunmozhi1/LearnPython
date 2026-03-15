from turtle import Screen, Turtle
from paddle import Paddle
from ball import Ball
from score import Scoreboard
import time

P1_POSITION = (-630,0)
P2_POSITION = (620,0)
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 600
NAME_COLOUR = "grey"
SCOREBOARD_FONT = ("Courier", 30, "normal")
WINNING_SCORE = 2
PLAYER_NAME_POSITION = [(-300, 0.0), (300,0.0)]
ALIGNMENT = "center"

def draw_divider(colour):
    divider = Turtle(shape="square")
    divider.color(colour)
    divider.shapesize(stretch_len=.125, stretch_wid=SCREEN_HEIGHT/10)   
    divider.goto(0,SCREEN_HEIGHT/2)
    divider.showturtle()    
    return divider

def write_names():
    name=Turtle()
    name.hideturtle()
    name.color(NAME_COLOUR)
    name.penup()
    name.goto(PLAYER_NAME_POSITION[0])
    name.write(f"{player_1}", align=ALIGNMENT, font=SCOREBOARD_FONT)
    name.goto(PLAYER_NAME_POSITION[1])
    name.write(f"{player_2}", align=ALIGNMENT, font=SCOREBOARD_FONT)

def write_winner(winner):
    winner_turtle=Turtle()
    winner_turtle.hideturtle()
    winner_turtle.color("yellow")
    winner_turtle.penup()
    winner_turtle.goto((0, -100.0))
    winner_turtle.write(f"👑{winner} wins! 👑", align=ALIGNMENT, font=SCOREBOARD_FONT)

## SCREEN ACTIONS
s = Screen()
s.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
s.bgcolor("black")
s.title("PINGY-PONGY")
s.tracer(0)
player_1 = s.textinput("Player-1", "Enter your name:")
player_2 = s.textinput("Player-2", "Enter your name:")
s.update()
## DRAWING ACTIONS
divider = draw_divider("white")
write_names()
## OBJECT ACTIONS
p1 = Paddle(P1_POSITION,"blue")
p2 = Paddle(P2_POSITION,"red")
b = Ball()
scoreboard = Scoreboard()  
scoreboard.update_scoreboard()

s.listen()
s.onkeypress(p1.start_move_up, "w")
s.onkeyrelease(p1.stop_move_up, "w")
s.onkeypress(p1.start_move_down, "s")
s.onkeyrelease(p1.stop_move_down, "s")

s.onkeypress(p2.start_move_up, "i")
s.onkeyrelease(p2.stop_move_up, "i")
s.onkeypress(p2.start_move_down, "k")
s.onkeyrelease(p2.stop_move_down, "k")
# s.onkey(b.move, "space")

game_is_on = True
while game_is_on:
    s.update()
    b.move()
    time.sleep(.01)

    if b.wall_hit():
        b.bounce_y()

    if b.paddle_hit(p1,p2):
        b.bounce_x()
    
    if b.xcor() > 640:
        scoreboard.l_point()
        b.reset_position()
        

    if b.xcor() < -640:
        scoreboard.r_point()
        b.reset_position()
    
    if scoreboard.l_score == WINNING_SCORE or scoreboard.r_score == WINNING_SCORE:
        game_is_on = False 

if not game_is_on:
    divider.hideturtle()
    divider.clear()
    if scoreboard.l_score == WINNING_SCORE:
        write_winner(player_1)
    else:
        write_winner(player_2)
    s.update()
    


s.exitonclick()