from tkinter import *

window = Tk()
window.title("Miles to KM Converter")
window.minsize(width=500, height=500)
window.config(padx=100, pady=100)

#Label
miles_label = Label(text="Miles", font=("Arial", 15, "bold"))
miles_label.grid(row=0, column=2)
miles_label.config(padx=10, pady=10)

km_label = Label(text="Km", font=("Arial", 15, "bold"))
km_label.grid(row=1, column=2)
km_label.config(padx=10, pady=10)

equal_label = Label(text="is equal to", font=("Arial", 15, "bold"))
equal_label.grid(row=1, column=0)
equal_label.config(padx=10, pady=10)

#Entry
miles_entry = Entry(width=10)
miles_entry.grid(row=0, column=1)

def miles_to_km():
    miles = miles_entry.get()
    km = float(miles) * 1.60934
    km_value = Label(text=f"{km}", font=("Arial", 15, "bold"))
    km_value.grid(row=1, column=1)
    km_value.config(padx=10, pady=10)


#Button
button = Button(text="Calculate", command=miles_to_km)
button.grid(row=2, column=1)
button.config(padx=10, pady=10)

window.mainloop()
