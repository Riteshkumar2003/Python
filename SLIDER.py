#CREATING A SLIDER
from tkinter import *
root=Tk()
root.title("CREATING A SLIDER")
Vertical=Scale(root,from_=0,to=200)
Vertical.pack()
Horizontal=Scale(root,from_=0,to=500,orient=HORIZONTAL)
Horizontal.pack()
def slide():
    label_1=Label(root,text=Vertical.get())
    label_1.pack()
    label_2=Label(root,text=Horizontal.get())
    label_2.pack()
    root.geometry(str(Horizontal.get())+"x"+str(Vertical.get()))
button=Button(root,bg="yellow",fg="green",text="Clickme",command=slide)
button.pack()
root.mainloop()
