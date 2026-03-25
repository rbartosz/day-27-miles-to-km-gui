from string.templatelib import convert
from tkinter import *
window = Tk()
window.title("Mile to Km Converter")
window.minsize(150, 100)
window.config(padx=20, pady=20)

# new_label = Label(text="Hello World", font=("Arial", 25))
# new_label.grid(row=0, column=0)
#
# def button_clicked():
#     new_label.config(text=f"{input.get()}")
#
# button = Button(text="Click me", command=button_clicked)
# button.grid(row=1, column=1)
#
# button2 = Button(text="Click me", command=button_clicked)
# button2.grid(row=0, column=2)
#
# input = Entry()
# input.grid(row=2, column=3)

def convertIt():
    miles = input.get()
    km = int(miles) * 1.6
    km_value["text"] = f"{km}"

input = Entry()
input.grid(row=0, column=1)

miles_label = Label(text="Miles")
miles_label.grid(row=0, column=2)

is_equal_label = Label(text="is equal to")
is_equal_label.grid(row=1, column=0)

km_label = Label(text="Km")
km_label.grid(row=2, column=2)

km_value = Label(text="0")
km_value.grid(row=1, column=1)

calculate_button = Button(text="Calculate", command=convertIt)
calculate_button.grid(row=2, column=1)

window.mainloop()