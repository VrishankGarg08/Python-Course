from tkinter import *
from datetime import date
ROOT = Tk()
ROOT.title("Workshop Participant Greeting")
ROOT.geometry("400x300")
HEADING = Label(ROOT,text="Workshop Welcome Desk",fg="white",bg="#072F5F",height=1,width=300)
NAME_LABEL = Label(ROOT,text="Participant Name",bg="#3895D3")
NAME_ENTRY = Entry(ROOT)
def DISPLAY_WELCOME():
    NAME = NAME_ENTRY.get()
    TEXT_BOX.delete(1.0, END)
    GREETING = "Hello " + NAME + "!\n"
    MESSAGE = "Welcome to the workshop.\n"
    WORKSHOP_DATE = "Date: " + str(date.today())
    TEXT_BOX.insert(END, GREETING)
    TEXT_BOX.insert(END, MESSAGE)
    TEXT_BOX.insert(END, WORKSHOP_DATE)
TEXT_BOX = Text(
    ROOT,
    height=4,
    width=40)
WELCOME_BUTTON = Button(
    ROOT,
    text="Check In",
    command=DISPLAY_WELCOME,
    height=1,
    bg = "#1261A0",
    fg="white")
HEADING.pack()
NAME_LABEL.pack(pady=10)
NAME_ENTRY.pack()
WELCOME_BUTTON.pack(pady=10)
TEXT_BOX.pack()

ROOT.mainloop()