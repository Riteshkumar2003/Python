from tkinter import *
root= Tk()
#WIDTH X HEIGHT
root.geometry("655x333")
#WIDTH,HEIGHT
root.minsize(200,100)
root.title("Sasta Pycharm")
f1= Frame(root,bg="grey",borderwidth=6,relief=SUNKEN)
f1.pack(side=LEFT,fill="y")

f2= Frame(root,bg="grey", borderwidth=8,relief=SUNKEN)
f2.pack(side=TOP,fill="x")

l=Label(f1,text="Project Tkinter - Pycharm ") #LABEL IS A DISPLAY BOX WHERE WE CAN DISPLAY TEXT OR IMAGE.
l.pack(pady=142)
l=Label(f2,text="Welcome to pycharm editor", font=("Bold",9))
l.pack(padx=142)
l=Label(root,text="Python libraries are very creative",font="Bold 19", foreground="green")
l.pack()
root.mainloop()
