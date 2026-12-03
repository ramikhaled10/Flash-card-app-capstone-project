from tkinter import *
import pandas as pd
import random

from pandas.core.interchange.dataframe_protocol import DataFrame

BACKGROUND_COLOR = "#B1DDC6"
random_card={}
try:
    df=pd.read_csv("data\\words_to_learn.csv")
except FileNotFoundError:
    data=pd.read_csv("data\\french_words.csv")
    to_learn = data.to_dict(orient="records")
else:
    to_learn = df.to_dict(orient="records")

def random_word():
    global random_card,word1,old_image,flip_timer
    canvas.after_cancel(flip_timer)
    random_card=random.choice(to_learn)
    word1=random_card["French"]
    french_title="French"
    canvas.itemconfig(title,fill="black")
    canvas.itemconfig(word, fill="black")
    canvas.itemconfig(canvas_image, image=old_image)
    canvas.itemconfig(title, text=french_title)
    canvas.itemconfig(word, text=word1)
    screen.after(3000, flip_card)

def flip_card():
    global new_image , random_card
    canvas.itemconfig(canvas_image,image=new_image)
    word2=random_card["English"]
    canvas.itemconfig(title, text="English")
    canvas.itemconfig(word, text=word2)
    canvas.itemconfig(title,fill="white")
    canvas.itemconfig(word, fill="white")
def is_known():
    to_learn.remove(random_card)
    data1=pd.DataFrame(to_learn)
    data1.to_csv("data\\words_to_learn.csv",index=False)
    random_word()



screen=Tk()
screen.title("Flash Card App")
screen.config(padx=50, pady=50,bg=BACKGROUND_COLOR)
canvas=Canvas(width=800,height=526,bd=0,highlightthickness=0,bg=BACKGROUND_COLOR)
flip_timer=screen.after(3000,flip_card)
old_image=PhotoImage(file="images\\card_front.png")
new_image=PhotoImage(file="images\\card_back.png")
canvas_image=canvas.create_image(400,263, image=old_image)
title=canvas.create_text(400,150,text="",font=("Arial",40,"italic"))
word=canvas.create_text(400,263,text="",font=("Arial",60,"bold"))
canvas.grid(row=1,column=1,columnspan=2)
right_image = PhotoImage(file="images\\right.png")
right_btm=Button(image=right_image,highlightthickness=0,command=is_known)
right_btm.grid(row=2,column=2)
wrong_image = PhotoImage(file="images\\wrong.png")
wrong_btm=Button(image=wrong_image, highlightthickness=0, command=random_word)
wrong_btm.grid(row=2,column=1)
random_word()






















screen.mainloop()