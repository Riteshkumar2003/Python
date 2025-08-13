#DIALOG BOX
from tkinter import *
from tkinter import messagebox
root=Tk()
root.title("Creating Popups")
def popup():
    Response=messagebox.askyesno("This is my popup !","Hello world")
    if Response==1:
        Label(root,text="You clicked Yes !").pack()
    else:
        Label(root,text="You clicked No !").pack()
    
Button(text="click", bg="red", fg="yellow",command=popup).pack()
root.mainloop()
#FOUR TYPES OF MESSAGEBOXES ARE THERE:
"""showerror
showinfo
showwarning
askyesno
askokcancel
askquestion"""


