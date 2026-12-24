# TOPIC = WIDGETs
# ACTIVITY 2 :
import tkinter as tk 
from datetime import date
WINDOW = tk.Tk()
WINDOW.title("GETTING STARTED WITH WIDGETS")
WINDOW.geometry("400x300") # GEOMENTRY = WNIDOW SIZE
LABEL_1 = tk.Label(text="Hey There !",fg="white",bg="black",height=1,width=300)#ATTRIBUTES OF LABEL=TEXT,FOREGROUND,BACKGROUND,HEIGHT & WIGTH 
NAME_LABEL = tk.Label(text="Enter Your Full Name.")
NAME_ENTRY = tk.Entry()
def DISPLAY():
    NAME = NAME_ENTRY.get()
    MSG  = "WELCOME TO THE APPLICATION \n TODAY'S DATE IS :" # \n Makes THE TEXT COME IN THE NEXT LINE
    GREET = "HELLO " + NAME + "\n"
    TEXT_BOX.insert(tk.END,GREET)
    TEXT_BOX.insert(tk.END,MSG)
    TEXT_BOX.insert(tk.END,date.today())
TEXT_BOX  = tk.Text(height = 3)
BUTTON = tk.Button(text="Let's Begin !",fg="white",bg="black",command = DISPLAY) #BUTTON = CLICKABLE SUBSTANCE 
LABEL_1.pack()
NAME_LABEL.pack()
NAME_ENTRY.pack()
TEXT_BOX.pack()
BUTTON.pack()
WINDOW.mainloop()