from tkinter import *
from tkinter import messagebox
from passwordGenerator import PasswordGenerator as pg
import pandas as pd
import json

IMAGE_PATH = "PYTHON - PROJECTS/Password Manager/logo.png"
BG_COLOR = "#76ABAE"
BG_PASS_COLOR = "#76ae96"
BG_COLOR_FILE = "#000000"
FG_COLOR_FILE = "#FFFFFF"
PADY = 1
EMAIL = "mozhi.infy@gmail.com"
FONT = ("Courier", 10, "bold")

#### TODO: Add search functionality
def search_password():
    df = pd.read_csv("passwords.csv")
    entry_value = website_entry.get()
    for index, row in df.iterrows():
        if row.WEBSITE == entry_value:
            search_found = {row.WEBSITE: {"email": row.USERNAME, "password": row.PASSWORD}}
            search_found_json = f"Email:\t\t{row.USERNAME}\nPassword:\t{row.PASSWORD}"
            messagebox.showinfo(title=f"{row.WEBSITE}", message=search_found_json)
            return
    messagebox.showerror(title=f"{entry_value}", message=f"No Entry Found for {entry_value}")


# TODO: Add view password file functionality
def view_password_file():
    try:
        df = pd.read_csv("passwords.csv")
    except FileNotFoundError:
        messagebox.showerror(title="Error", message="No passwords file found.")
        return

    window1 = Toplevel()
    window1.title("Password File")
    window1.config(padx=20, pady=20, bg=BG_PASS_COLOR)

    canvas = Canvas(window1, width=200, height=200, bg=BG_PASS_COLOR, highlightthickness=0)
    logo_img = PhotoImage(file=IMAGE_PATH)
    canvas.image = logo_img  # Keep reference to avoid garbage collection
    canvas.create_image(100, 100, image=logo_img)
    canvas.grid(row=0, column=0, columnspan=len(df.columns))
    
    for col_num, col_name in enumerate(df.columns):
        lab = Label(window1, text=col_name, font=FONT, bg=BG_PASS_COLOR, fg=FG_COLOR_FILE)
        lab.grid(row=1, column=col_num, padx=5, pady=5, sticky="w")

    def toggle_password(btn, actual_text):
        if btn.cget("text") == "👁":
            btn.config(text=actual_text)
        else:
            btn.config(text="👁")

    for row_num, row in df.iterrows():
        for col_num, value in enumerate(row):
            if df.columns[col_num] == "PASSWORD":
                frame = Frame(window1, bg=BG_COLOR_FILE)
                frame.grid(row=row_num+2, column=col_num, padx=5, pady=2, sticky="w")

                view_btn = Button(frame, text="👁", bg=BG_COLOR_FILE, fg=FG_COLOR_FILE, width=15)
                view_btn.config(command=lambda v=value, b=view_btn: toggle_password(b, v))
                view_btn.grid(row=0, column=0)
                
                copy_btn = Button(frame, text="COPY", bg=BG_COLOR_FILE, fg=FG_COLOR_FILE)
                copy_btn.config(command=lambda v=value, c=df.columns[col_num], b=copy_btn: copy_to_clipboard(c, v, b))
                copy_btn.grid(row=0, column=1, padx=(0, 2))
                
            else:
                btn = Button(window1, text=str(value), bg=BG_COLOR_FILE, fg=FG_COLOR_FILE, anchor="w")
                btn.config(command=lambda v=value, c=df.columns[col_num], b=btn: copy_to_clipboard(c, v, b))
                btn.grid(row=row_num+2, column=col_num, padx=5, pady=2, sticky="we")

def copy_to_clipboard(text_type, text, btn=None):
    window.clipboard_clear()
    window.clipboard_append(text)
    if btn is not None:
        btn.config(bg="light green", fg="black")
    messagebox.showinfo(title="Success", message=f"{text_type} Copied to clipboard")
    
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    pass_gen = pg()
    # pass_gen.define_password_length()
    password = pass_gen.generate_password()
    # password = pass_gen.shuffle_password()
    password_entry.delete(0, END)
    password_entry.insert(0,password)
    password_entry.clipboard_append(password)
    messagebox.showinfo(title="Success", message="Password copied to clipboard")

# ----------------------------  PASSWORD FILE OPERATIONS ------------------------------- #
def create_password_file():
    try:
        with open("passwords.csv", "r") as file:
            pass
    except FileNotFoundError:
        with open("passwords.csv", "w") as file:
            file.write(f"WEBSITE,USERNAME,PASSWORD\n")

def save_password():
    with open("passwords.csv", "a") as file:
        if website_entry.get() != "" and password_entry.get() != "" and username_entry.get() != "":
            if messagebox.askyesno(title="CONFIRM ENTRY", message=f"Website:\t\t{website_entry.get()}\nUsername:\t{username_entry.get()}\nPassword:\t{password_entry.get()}\n"):
                file.write(f"{website_entry.get()},{username_entry.get()},{password_entry.get()}\n")
                messagebox.showinfo(title="Success", message="Password saved successfully")
                website_entry.delete(0, END)
                username_entry.delete(0, END)
                username_entry.insert(0,EMAIL)
                password_entry.delete(0, END)
        else:
            messagebox.showerror(title="Error", message="Please fill in all the fields")

def reset_password_file():
    with open("passwords.csv", "w") as file:
        file.write(f"WEBSITE,USERNAME,PASSWORD\n")
        

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50, bg=BG_COLOR)

canvas = Canvas(width=200, height=200, bg=BG_COLOR, highlightthickness=0)
logo_img = PhotoImage(file=IMAGE_PATH)  
canvas.create_image(100, 100, image=logo_img)
canvas.grid(row=0, column=1)

website_label = Label(text="Website", bg=BG_COLOR)
website_label.grid(row=1, column=0,pady=PADY)

website_entry = Entry(width=33)
website_entry.grid(row=1, column=1,pady=PADY)
website_entry.focus()

search_button = Button(text="Search", width=15,command=search_password)
search_button.grid(row=1, column=2, pady=PADY)

username_label = Label(text="Email/Username", bg=BG_COLOR)
username_label.grid(row=2, column=0,pady=PADY)

username_entry = Entry(width=51)
username_entry.grid(row=2, column=1, columnspan=2,pady=PADY)
username_entry.insert(0,EMAIL)

password_label = Label(text="Password", bg=BG_COLOR)
password_label.grid(row=3, column=0,pady=PADY)

password_entry = Entry(width=33)
password_entry.grid(row=3, column=1,pady=PADY)

password_generate_button = Button(text="Generate password", command=generate_password)
password_generate_button.grid(row=3, column=2)

add_button = Button(text="Add", width=28,command=save_password)
add_button.grid(row=4, column=1, pady=PADY)

view_password_file_button = Button(text="View Password File", width=15,command=view_password_file)
view_password_file_button.grid(row=4, column=2, pady=PADY)

create_password_file()
# reset_password_file()
window.mainloop()