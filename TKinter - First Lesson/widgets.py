from tkinter import *
from datetime import date
window = Tk()
window.geometry('500x400')
window.title("Getting Started with Widgets")

label = Label(text="Hey There!", bg="blue", fg="white", width=500)
label.pack()
label_fullname = Label(text="Full Name", bg="lightblue", fg="darkblue")
label_fullname.pack()
namebox = Entry()
namebox.pack()
def display():
    name = namebox.get()
    message = "Hello "+name+"\n"
    display_text.insert(END, message)
    message1 = "Welcome to the application!"+"\n"
    display_text.insert(END, message1)
    date_message = "Today's date is "+ str(date.today())
    display_text.insert(END, date_message)
button_begin = Button(text="Begin", bg="lightgreen", fg="black", command=display)
button_begin.pack()
display_text = Text(height=3)
display_text.pack()
window.mainloop()