#MENUS AND SUB MENUS
from tkinter import *
root=Tk()
root.geometry("733x566")
def myfunc():
    print("A random function")

mymenu=Menu(root)
#ADD COMMAND FUNCTION ADDS OPTIONS IN MENUBAR
'''mymenu.add_command(label="File", command=myfunc)
mymenu.add_command(label="Exit", command=quit)
root.config(menu=mymenu)''' # menu=mymenu tells us where we have to pack our Menubar
m1=Menu(mymenu,tearoff=0)
m1.add_command(label="New project",command=myfunc)
m1.add_command(label="Save",command=myfunc)
m1.add_command(label="Save as",command=myfunc)
m1.add_command(label="Print",command=myfunc)
root.config(menu=mymenu)
mymenu.add_cascade(label="File",menu=m1) # ENABLES OPTION UNDER WHICH OTHER OPTIONS WILL BE AVAILABLE
root.mainloop()
