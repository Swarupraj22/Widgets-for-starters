from tkinter import *
from datetime import date

root=Tk()
root.title('Getting Started with Widgets')
root.geometry('400x300')

lbl=Label(text='Hey There!',fg='blue',bg='yellow',height=1,width=300)
lbl.pack()

name_lbl=Label(text='Full name:',bg='lightblue')
name_lbl.pack()


name_entry=Entry()
name_entry.pack()

def display():
    name=name_entry.get()
    global Message
    Message="Welcome to the application!\nToday's date is:"
    greet="Hello:"+name+ "\n"
    
    text_box.insert(END,greet)
    text_box.insert(END,Message)
    text_box.insert(END,date.today())

text_box=Text(height=3)
btn=Button(text="begin",command=display,height=1,bg='blue',fg='white')
text_box.pack()
btn.pack()

root.mainloop()