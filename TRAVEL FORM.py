#GRID LAYOUT

from tkinter import *
def getval():
    print(f"{namevalue.get(),phonevalue.get(),gendervalue.get(),emergencyvalue.get(),paymentvalue.get(),foodservicevalue.get()}")
    with open("DATA.txt","a") as f:
        f.write(f"{namevalue.get(),phonevalue.get(),gendervalue.get(),emergencyvalue.get(),paymentvalue.get(),foodservicevalue.get()}\n")

root=Tk()
root.geometry("644x344")
root.title("WELCOME TO WORLD'S BEST TRAVELLING SERVICES")
#HEADING
Label(root,text="Welcome to Ritesh Travels",font="comicsansms 13 bold",pady=20).grid(row=0,column=3)
#CREATING LABELS
name=Label(root,text="Name")
phone=Label(root,text="Phone")
gender=Label(root,text="Gender")
emergency=Label(root,text="Emergency Contact")
paymentmode=Label(root,text="Payment Mode")
#PACKING
name.grid(row=1,column=2)
phone.grid(row=2,column=2)
gender.grid(row=3,column=2)
emergency.grid(row=4,column=2)
paymentmode.grid(row=5,column=2)

#TKINTER VARIABLES FOR STORING ENTERIES
namevalue=StringVar()
phonevalue=StringVar()
gendervalue=StringVar()
emergencyvalue=StringVar()
paymentvalue=StringVar()
foodservicevalue=IntVar()

#ENTRIES FOR OUR FORM
nameentry=Entry(root,textvariable=namevalue)
phoneeentry=Entry(root,textvariable=phonevalue)
genderentry=Entry(root,textvariable=gendervalue)
emergencyentry=Entry(root,textvariable=emergencyvalue)
paymententry=Entry(root,textvariable=paymentvalue)
#PACKING
nameentry.grid(row=1,column=3)
phoneeentry.grid(row=2,column=3)
genderentry.grid(row=3,column=3)
emergencyentry.grid(row=4,column=3)
paymententry.grid(row=5,column=3)

#CHECKBOX
foodservice=Checkbutton(text="want to prebook your meals ?",variable=foodservicevalue)
foodservice.grid(row=6,column=3)
#BUTTON
Button(text="Submit",command=getval).grid(row=7,column=3)



root.mainloop()
