from tkinter import *
import pandas as pd
import random
from tkinter import messagebox

df = None
# Load the CSV into a DataFrame
try:
    df = pd.read_csv('data/words_to_learn.csv')
except FileNotFoundError:
    df = pd.read_csv('data/french_words.csv')
except pd.errors.EmptyDataError:
    df = pd.read_csv('data/french_words.csv')
finally:
    new_dict ={row.French:row.English for (index,row) in df.iterrows()}
    to_learn = df.to_dict(orient="records")

FONT_NAME = "Courier"
BACKGROUND_COLOR = "#B1DDC6"
current_card = {}

def wrong_button_press():
    global current_card
    next_card()

def right_button_press():
    global current_card
    to_learn.remove(current_card)
    data = pd.DataFrame(to_learn)
    data.to_csv("data/words_to_learn.csv" ,index=False)
    next_card()

def next_card():
    global current_card,flip
    window.after_cancel(flip)
    if not len(to_learn) == 0:
        current_card = random.choice(to_learn)
        canvas.itemconfig(language, text="French")
        canvas.itemconfig(card, image=front)
        canvas.itemconfig(word,text=current_card["French"])
        # print(current_card)
        flip = window.after(5000,func=flip_card)
    else:
        messagebox.showinfo("Information", f"You have learned all the words. App will close now.")
        flip = window.after(5000, func=exit)

def flip_card():
    global flip
    canvas.itemconfig(language, text="English")
    canvas.itemconfig(card, image=back)
    canvas.itemconfig(word, text=current_card["English"])

window = Tk()
window.title("Learn French")
window.config(padx=10,pady=30,bg=BACKGROUND_COLOR)

flip = window.after(5000,func=flip_card)

front = PhotoImage(file="images/card_front.png")
back = PhotoImage(file="images/card_back.png")
right = PhotoImage(file="images/right.png")
wrong = PhotoImage(file="images/wrong.png")

canvas = Canvas(width=900, height=550,bg=BACKGROUND_COLOR,highlightthickness=0)
card = canvas.create_image(450, 275, image=front)
language = canvas.create_text(450,180,text="",fill="black",font=(FONT_NAME,60,"italic"))
word = canvas.create_text(450,300,text="",fill="black",font=(FONT_NAME,60,"bold"))
canvas.grid(column = 1 ,row =1,columnspan=6)

wrong_button = Button(image=wrong,highlightthickness=0,highlightbackground=BACKGROUND_COLOR,command=wrong_button_press)
wrong_button.image = wrong # Keep a reference!
wrong_button.grid(column = 2, row = 2)

right_button = Button(image=right,highlightthickness=0,highlightbackground=BACKGROUND_COLOR,command=right_button_press)
right_button.image = right
right_button.grid(column=5,row = 2)

next_card()
window.mainloop()
