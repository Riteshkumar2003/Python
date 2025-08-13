from tkinter import *
from tkinter import messagebox
root=Tk()
root.title("Creating Popups")
def popup():
    messagebox.showinfo("This is my popup !","Hello world")
Button(text="click", bg="red", fg="yellow",command=popup).pack()
root.mainloop()
