#CREATING CHECKBOXES
from tkinter import *
root=Tk()
root.title("Creating Checkboxes")
var=IntVar()
c=Checkbutton(root,text="click on this",variable=var)
c.pack()
def get():
    mylabel=Label(root,text=var.get())#CHECKBUTTON aur RADIOBUTTON mein variable ki value lete hai
    mylabel.pack()
button=Button(root,bg="red",fg="yellow",text="Show Selection",command=get)
button.pack()
root.mainloop()
