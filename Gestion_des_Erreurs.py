#coding:utf-8
'''
import tkinter

def hello():
    print("Hello sur le terminal")

app = tkinter.Tk()

button_quit = tkinter.Button(app, text="OK" , width= 20, height=5 , command=hello )

button_quit.pack()
app.mainloop()
check_widget = tkinter.Checkbutton(app, text="Publier ?", offvalue=2, onvalue=5)

radio_widget = tkinter.Radiobutton(app, text= "Homme", value=1)
radio_widget2 = tkinter.Radiobutton(app, text= "Femme", value=0)

radio_widget.pack()
radio_widget2.pack()

check_widget.pack()


import tkinter


app = tkinter.Tk()
scale_w = tkinter.Scale(app, from_=10, to=100, tickinterval=25)

spin_w = tkinter.Spinbox(app, from_=1, to=10)

scale_w.pack()
spin_w.pack()
lb = tkinter.Listbox(app)
lb.insert(1, "Windows")
lb.insert(2, "GNU/Linux")
lb.insert(3, "MacOS")


app.mainloop()
'''

import tkinter
from tkinter import messagebox

def show_modal_window():
    messagebox.askyesno("sondage", "Quel est notre muscle")

app = tkinter.Tk()

btn = tkinter.Button(app, text="Declancher une erreur", command=show_modal_window)

btn.pack()

app.mainloop()