from tkinter import *
from tkinter.ttk import Combobox
import tkinter as tk
main=tk.Tk()
main.title("SAFE T WHEELS")
main.geometry('1200x800')
main.config(bg="light blue")
#label
l=Label(main,font=("Times New Roman",20),fg="black",bg="lavender",text="Create Account").place(x=570,y=100)
nl=Label(main,font=("Arial",17),fg="black",text="Name").place(x=500,y=200)
pl=Label(main,font=("Arial",17),fg="black",text="Password").place(x=500,y=270)
cl=Label(main,font=("Arial",17),fg="black",text="select state").place(x=500,y=340)
gl=Label(main,font=("Arial",17),fg="black",text="Gender").place(x=500,y=410)



def show():
    name=ne.get()
    pwd=pe.get()
    place=places.get()
    gen=gender.get()
    print("name:",name)
    print("Password:",pwd)
    print("state:",place)
    print("Gender:",gen)
    
         
    
ne=Entry(main)
ne.place(x=700,y=205)
pe=Entry(main,show='*')
pe.place(x=700,y=275)

Button(main,text='submit',command=show).place(x=640,y=550)


places=Combobox(main)
places["values"]=("select","tamilnadu","karnataka","kerala","nepal")
places.current(0)
places.place(x=700,y=350)


gender=StringVar(value='Male')

rb=Radiobutton(main,text="Male",variable=gender,value="Male")
rb.place(x=700,y=420)
rb1=Radiobutton(main,text="Female",variable=gender,value="Female")
rb1.place(x=770,y=420)



""""
main_frame.columnconfigure(0, weight=1)
main_frame.columnconfigure(1, weight=1)
"""
