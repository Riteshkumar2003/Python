#RADIOBUTTON
"""from tkinter import *
root=Tk()
root.title("Creating Radio Button")
r=IntVar()
r.set("2")
def hello(value):
    Label=Label(root,text=value)
    Label.pack()
Button1=Radiobutton(root,text="option1",variable=r,value=1,command=lambda:hello(2))
Button1.pack()
Button2=Radiobutton(root,text="option2",variable=r,value=2,command=lambda:clickme(r.get()))
Button2.pack()
Label=Label(root,text=r.get())
Label.pack()
root.mainloop()"""

from tkinter import *
root=Tk()
root.title("RadioButtons Creation")
pizza=StringVar()
pizza.set("Pepperoni")
MODES=[ ("Pepperoni","Pepperoni"),("Panner","Panner"),("Mushroom","Mushroom"),("onion","onion")
]
for text,mode in MODES:
    Radiobutton(text=text,value=mode,variable=pizza).pack(anchor=W)
root.mainloop()
