from tkinter import *

  
window = Tk()
window.title("My First GUI Program")
window.minsize(width=600, height=400)

# Label
my_label = Label(text="label Me ", font=("Arial", 24, "bold"))
# my_label.pack()
my_label.grid(row=0, column=0)

def button_clicked():
    print("I Got Clicked")
    my_label.config(text=entry.get())
    entry.config(state="readonly")
Button(text="Ok", command = button_clicked, font=("Courier New", 10, "bold")).grid(row=1, column=1)
Button(text="Cancel", font=("Courier New", 10, "bold")).grid(row=0, column=2)

#Entries
entry =  Entry(width=35,fg="yellow",bg="black")
entry.insert(END, string="Some text to begin with.")
entry.grid(row=2, column=3)


# #TEXt
# text = Text(bg="White", fg="black",width=20, height=5)
# text.insert(END, "Some text to begin with.")
# text.pack()
# text.focus()
# text.get("1.0", END)

# #SPINBOX
# spinbox = Spinbox(fg="white",bg="black", from_=0, to=10, width=5)
# spinbox.pack()
# print (f"SPINBOX: {spinbox.get()}")


# #SCALE
# scale = Scale(fg="white",bg="black", from_=0, to=100, resolution=1)
# scale.pack()
# print (f"SCALE: {scale.get()}")

# #Checkbutton
# def checkbutton_used():
#     #Prints 1 if On button checked, otherwise 0.
#     print(checked_state.get())

# #variable to hold on to checked state, 0 is off, 1 is on.
# checked_state = IntVar()
# checkbutton = Checkbutton(text="Is On?", variable=checked_state, command=checkbutton_used)
# checked_state.get()
# checkbutton.pack()

# #Radiobutton
# def radio_used():
#     print(radio_state.get())
# #Variable to hold on to which radio button value is checked.
# radio_state = IntVar()
# radiobutton1 = Radiobutton(bg="black", fg="red", text="Opt-1", value=10, variable=radio_state, command=radio_used)
# radiobutton2 = Radiobutton(bg="black", fg="yellow", text="Opt-2", value=20, variable=radio_state, command=radio_used)
# radiobutton1.pack()
# radiobutton2.pack()

# #Listbox
# def listbox_used(event):
#     # Gets current selection from listbox
#     print(listbox.get(listbox.curselection()))

# listbox = Listbox(height=4, fg="white",bg="black")
# fruits = ["Apple", "Pear", "Orange", "Banana"]
# for item in fruits:
#     listbox.insert(fruits.index(item), item)
# listbox.bind("<<ListboxSelect>>", listbox_used)
# listbox.pack()

window.mainloop()
