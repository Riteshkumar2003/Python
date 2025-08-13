#GRID WIDGET AND ENTERY WIDGET
""" THERE ARE TWO WAYS OF DOING PACKING:
1. USING pack()
2. USING Grid(),grid takes two arguments:row and column"""
from tkinter import *
root=Tk()
root.geometry("655x33")
root.title("USERNAME AND PASSWORD")
user=Label(root,text="Username")
password=Label(root,text="Password")
user.grid()
password.grid(row=1)
'''VARIABLE CLASSES IN tkinter ARE:
1.BooleanVar
2.DoubleVar
3.IntVar
4.StringVar '''
uservalue=StringVar()
passvalue=StringVar()
userentry=Entry(root,textvariable=uservalue)
passentry=Entry(root,textvariable=passvalue)
userentry.grid(row=0,column=1)
passentry.grid(row=1,column=1)
Button(text="Submit").grid()

root.mainloop()
