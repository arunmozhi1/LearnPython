import turtle as tur
import random as r  

colors = ["red", "blue", "green", "yellow", "purple", "orange", "violet"]
s = tur.Screen()
s.setup(width=500, height=400)
s.title("Turtle Race")
s.bgcolor("black")

turtles = []
for index in range(7):
    turtle = tur.Turtle("turtle")
    turtle.color(colors[index])
    turtle.penup()
    turtle.goto(-230, 100 - index * 30)
    turtles.append(turtle)

player_count = int(s.textinput("Make your bet", "How many players will be playing?"))
players = []    

while player_count > 0:
    user_bet = []
    user_bet.append(s.textinput(f"Player[{player_count}]", "Enter your name: "))
    user_bet.append(s.textinput(f"{colors}?", "Enter your bet color: "))
    players.append(user_bet)
    player_count -= 1

def start_race():
    winFlag = False
    while not winFlag:
        for turtle in turtles:
            turtle.forward(r.randint(1, 10))
            if turtle.xcor() >= 230:
                winFlag = True
                turtle.hideturtle()
                turtle.home()
                turtle.write(f" {turtle.pencolor().upper()} turtle wins!", align="center", font=("Arial", 20, "normal"))
                for player in players:
                    if player[1].lower() == turtle.pencolor().lower():
                        turtle.write(f" {player[0]} wins!", align="center", font=("Arial", 20, "normal"))


s.listen()
s.onkeypress(start_race, "space")

s.exitonclick()