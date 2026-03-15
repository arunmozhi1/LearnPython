from turtle import Turtle

FILE_PATH = "C:/Users/earunmo/OneDrive - Ericsson/Documents/AntiGravity/PYTHON - PROJECTS/Snake Game/highscore.txt"

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.high_score = 0
        self.color("white")
        self.penup()
        self.goto(0, 270)
        self.hideturtle()
        with open(FILE_PATH, "r") as file:
            self.high_score = int(file.read())
        self.update_scoreboard()    
        
    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score} High Score: {self.high_score}", align="center", font=("Courier", 24, "normal"))
    
    def increase_score(self):
        self.score += 1
        self.update_scoreboard()
    
    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open(FILE_PATH, "w") as file:
                file.write(str(self.high_score))
        self.score = 0
        self.update_scoreboard()
        