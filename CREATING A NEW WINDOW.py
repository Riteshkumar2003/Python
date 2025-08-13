#CREATING A NEW WINDOW
from tkinter import *
from PIL import ImageTk,Image
root=Tk()
root.title("Creating a New Window")
root.geometry("766x766")
def open():
    top=Toplevel()#SMALL HOGA
    top.title("This is New Window")
    top.geometry("730x730")
    top.iconbitmap("C:/Users/RITESH THAKUR/Downloads")
    Label(top,text="This is New Window").pack()
    button_1=Button(top,fg="black",bg="red",text="Close window",command=top.destroy)
    button_1.pack()
    top.mainloop()
button=Button(root,bg="yellow",fg="black",text="click",command=open)
button.pack()
root.mainloop()
