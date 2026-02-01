from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("400x400")

def message():
    messagebox.showwarning("Alert by respond")

button = Button(root, text = "Scan for virus", command=message)

button.place(x = 40, y = 80)

root.mainloop()