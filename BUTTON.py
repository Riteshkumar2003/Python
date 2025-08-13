#HOW TO CREATE BUTTONS IN TKINTER
from tkinter import *
root=Tk()
def applyhere():
    a=input("Enter Name:")
    b=int(input("Enter Age:"))
    if b>=18:
        print("You can apply")
    else:
        print("You can't apply")

def print_1():
    print("Ritesh wants to be a good coder")
          
root.geometry("400x300")
f1=Frame(root,borderwidth=6)
f1.pack(side=TOP,anchor="n")
b1=Button(root,text="Apply Here",bg="grey",activebackground="red",activeforeground="green",command=applyhere)
b1.pack(side=LEFT)
b2=Button(root, text="Print",bg="grey",activebackground="orange",activeforeground="pink",command=print_1)
b2.pack(side=LEFT)
root.mainloop()
