from tkinter import *
window = Tk()
window.geometry('500x150')
window.title("Workshop Participation")
label1 = Label(text="Workshop Participation", bg="lightgreen", fg="black")
label1.pack()
label_name = Label(text="Enter Your Name", bg="white",fg="black")
label_name.pack()
textbox_name = Entry()
textbox_name.pack()
def display():
    name = textbox_name.get()
    message = "Hello "+name +"!"
    textbox.insert(END, message)
button = Button(text="Submit", bg="green", fg="black", command=display)
button.pack()
textbox = Text(height=1)
textbox.pack()
window.mainloop()