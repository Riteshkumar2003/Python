#CREATING DROPDOWNMENU
from tkinter import *
root=Tk()
root.title("Creating DROPDOWNMENU")
def show():
    mylabel=Label(root,text=clicked.get()).pack()
options=["Sunday","Monday","Tuesday","Wednesday","Thrusday","Friday","Saturday"]
clicked=StringVar()
clicked.set(options[0])
drop=OptionMenu(root,clicked,*options)
drop.pack()
button=Button(root,text="show selection",command=show)
button.pack()
root.mainloop()
