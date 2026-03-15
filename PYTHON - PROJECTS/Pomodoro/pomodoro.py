from tkinter import *

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier New"
WORK_MIN = .25
SHORT_BREAK_MIN = .0625
LONG_BREAK_MIN = .125
IMAGE_PATH = "PYTHON - PROJECTS/Pomodoro/tomato.png"
CHECKMARK = "✓"
REPS = 8
# ---------------------------- TIMER RESET ------------------------------- # 

# ---------------------------- TIMER MECHANISM ------------------------------- # 
timer = None
reps = 0

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def countdown(count):
    global timer
    min = count // 60
    sec = count % 60
    if sec < 10:
        sec = f"0{sec}"
    if min < 10:
        min = f"0{min}"
    canvas.itemconfig(timer_text, text=f"{min}:{sec}")
    if count > 0:
        timer = window.after(1000, countdown, count - 1)
    else:
        # Stop and trigger the next timer stage when count reaches zero!
        start_timer()
        if reps % 2 == 0:
            text.config(text=CHECKMARK * (reps // 2))

def start_timer():
    global reps
  
    if reps == REPS:
        reset_timer()
        return
    reps += 1
    start_button.config(state=DISABLED)
    
    print (reps)
    # 8th rep: long break
    if reps % REPS == 0:
        countdown(round(LONG_BREAK_MIN * 60))
        timer_label.config(text="Break", fg=RED)
    # 2nd, 4th, 6th rep: short break
    elif reps % 2 == 0:
        countdown(round(SHORT_BREAK_MIN * 60))
        timer_label.config(text="Break", fg=PINK)
    # 1st, 3rd, 5th, 7th rep: work
    else:
        countdown(round(WORK_MIN * 60))
        timer_label.config(text="Work", fg=GREEN)
        

def reset_timer():
    global reps
    reps = 0
    start_button.config(state=NORMAL)
    if timer is not None:
        window.after_cancel(timer)
    canvas.itemconfig(timer_text, text="00:00")
    timer_label.config(text="TIMER", fg=GREEN)


# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=YELLOW)

canvas = Canvas(width=200, height=224, highlightthickness=0, bg=YELLOW)
photo = PhotoImage(file=IMAGE_PATH)
canvas.create_image(100, 112, image=photo)
timer_text = canvas.create_text(100, 130, text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))
canvas.grid(row=1, column=1)

# Timer
timer_label = Label(text="TIMER", font=(FONT_NAME, 35, "bold"), bg=YELLOW, fg=GREEN)
timer_label.grid(row=0, column=1)

start_button = Button(text="Start", highlightthickness=0, bg=YELLOW, fg="black", command=start_timer)
start_button.grid(row=2, column=0)

reset_button = Button(text="Reset", highlightthickness=0, bg=YELLOW, fg="black", command=reset_timer)
reset_button.grid(row=2, column=2)

text = Label(font=(FONT_NAME, 20, "bold"), bg=YELLOW, fg=GREEN)
text.grid(row=3, column=1)


window.mainloop()
