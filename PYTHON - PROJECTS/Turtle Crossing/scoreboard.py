from turtle import Turtle

FONT = ("Courier", 24, "normal")
ALIGNMENT = "center"
POSITION = (0, 250)

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.level = 1
        self.color("grey")
        self.penup()
        self.goto(POSITION)
        self.hideturtle()
        self.update_score()

    def update_score(self):
        self.write(f"Score: {self.score} -> Level: {self.level}", align=ALIGNMENT, font=FONT)

    def increase_score(self):
        self.level += 1
        self.score += self.level * 10
        self.clear()
        self.update_score()

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align="center", font=FONT)
