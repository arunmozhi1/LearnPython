from turtle import Turtle, Screen
import pandas as pd 

FONT = ("Courier", 10, "normal")
ALIGNMENT = "center"
BASE_PATH = "PYTHON - PROJECTS/WeatherData-CSV/us-state/"
s = Screen()
s.title("US State Quiz")
file_shape = "blank_states_img.gif"
s.addshape(file_shape)
t = Turtle(file_shape)
t.showturtle()

state_file = BASE_PATH + "50_states.csv"
df = pd.read_csv(state_file)

t1 = Turtle("turtle")
t1.hideturtle()
t1.penup()

## Check if the entered state matches the state in the data frame then retreive the corresponding x and y fields
game_is_on = True
guessed_states = []
while game_is_on:
    state = s.textinput("Guess the state","Enter the State Name:")
    if state:
        state = state.title()
        state_data = df[df.state == state]
        if state_data.empty:
            print(f"State '{state}' was not found. The dataframe is empty.")
            game_is_on = False
            t1.home()
            t1.write("GAME OVER", align=ALIGNMENT, font=FONT)
        elif state == "Exit":
            break
        else:
            guessed_states.append(state)
            x_cor = state_data.x.item()
            y_cor = state_data.y.item()
            print(f"STATE: {state} Co-Ordinates: {x_cor},{y_cor}")
            pos = (x_cor,y_cor)
            t1.goto(pos)
            t1.hideturtle()
            t1.write(f"{state}", align=ALIGNMENT, font=FONT)


states_to_learn = df[df.state.isin(guessed_states) == False].state.to_list()
pd.DataFrame(states_to_learn, columns=["state"]).to_csv(BASE_PATH + "states_to_learn.csv", index=False)
s.exitonclick()