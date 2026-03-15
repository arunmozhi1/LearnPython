from tkinter import * 
from tkinter import messagebox
import pandas as pd
import random

BACKGROUND_COLOR = "#B1DDC6"
BASE_PATH = "PYTHON - PROJECTS/Flash Card/"
FLASH_CARD_FRONT_IMAGE = BASE_PATH + "images/card_front.png"
FLASH_CARD_BACK_IMAGE = BASE_PATH + "images/card_back.png"
FLASH_CARD_UNKNOWN_IMAGE = BASE_PATH + "images/wrong.png"
FLASH_CARD_KNOWN_IMAGE = BASE_PATH + "images/right.png"
TRANSLATION_FILE = BASE_PATH + "data/french_words.csv"
TRANSLATION_UNKNOWN_FILE = BASE_PATH + "data/unknown_words.csv"
FONT1 = ("Ariel", 40, "italic")
FONT2 = ("Ariel", 60, "bold")

#TODO --------------Read CSV File ----------------------
try:
    data = pd.read_csv(TRANSLATION_UNKNOWN_FILE)
except FileNotFoundError:
    messagebox.showinfo("Info", "Lets start learning French")
    try:
        data = pd.read_csv(TRANSLATION_FILE)
    except FileNotFoundError:
        messagebox.showerror("Error", "ORIGINAL File not found")
        window.destroy()
else:
    messagebox.showinfo("Info", "Lets continue learning French")
finally:
    # french_english_list = [{row.French: row.English} for (index, row) in data.iterrows()]
    #EG:{'donne': 'given'}
    french_english_list = data.to_dict(orient="records")
    print (f"Length When Program Starts: {len(french_english_list)}")
    #EG: {'French': 'fin', 'English': 'end'}
    # print(french_english_list)

#TODO --------------Pick a new Word ----------------------


flip_timer = None

def new_card():
    global new_word, flip_timer
    new_word = random.choice(french_english_list)
    # Cancel the previous alternating timer if it exists
    if flip_timer is not None:
        window.after_cancel(flip_timer)
    # Show the front card which starts the flipping cycle
    front_card()

def known_card():
    french_english_list.remove(new_word)
    print (f"Length After Removing: {len(french_english_list)}")
    pd.DataFrame(french_english_list).to_csv(TRANSLATION_UNKNOWN_FILE, index=False)
    new_card()

# TODO Build Canvas 
def build_canvas(image, title, word, color):
    # global canvas
    canvas.image = image
    canvas.itemconfig(card_image, anchor=CENTER, image=image)
    canvas.itemconfig(card_title, text=title,fill=color)
    canvas.itemconfig(card_word, text=word,fill=color)

#TODO --------------Flip Cards ----------------------
def back_card():
    global flip_timer
    image_back = PhotoImage(file=FLASH_CARD_BACK_IMAGE)
    build_canvas(image_back, "English", new_word["English"], "white")
    # Schedule the next flip to front_card
    flip_timer = window.after(3000, front_card)

def front_card():
    global flip_timer
    image_front = PhotoImage(file=FLASH_CARD_FRONT_IMAGE)
    build_canvas(image_front, "French", new_word["French"], "black")
    # Schedule the next flip to back_card
    flip_timer = window.after(3000, back_card)


#TODO --------------Setup UI ----------------------
window = Tk()
window.title("Flash Card")
window.config(padx=20, pady=20, bg=BACKGROUND_COLOR)

canvas = Canvas(window, width=800, height= 526, bg=BACKGROUND_COLOR, highlightthickness=0)
canvas.grid(row=0, column=0, columnspan=2)
image_front = PhotoImage(file=FLASH_CARD_FRONT_IMAGE)
card_image = canvas.create_image(400, 263, anchor=CENTER, image=image_front)
card_title = canvas.create_text(400, 150, text="Title", font=FONT1,fill="black")
card_word = canvas.create_text(400, 263, text="Word", font=FONT2,fill="black")
new_card()

image_unknown = PhotoImage(file=FLASH_CARD_UNKNOWN_IMAGE)
button_unknown = Button(image=image_unknown, highlightthickness=0)
button_unknown.grid(row=1, column=0)
button_unknown.config(command=new_card)

image_known = PhotoImage(file=FLASH_CARD_KNOWN_IMAGE)
button_known = Button(image=image_known, highlightthickness=0)
button_known.grid(row=1, column=1)
button_known.config(command=known_card)

window.mainloop()