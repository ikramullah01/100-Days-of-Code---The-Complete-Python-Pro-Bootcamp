from tkinter import *
import pandas as pd
import random

BACKGROUND_COLOR = "#B1DDC6"
# ---------------------------- READ FROM FILE ------------------------------- #
try:
    file_content = pd.read_csv("data/to_learn.csv")
except FileNotFoundError:
    file_content = pd.read_csv("data/french_words.csv")
finally:
    french_words = file_content.to_dict(orient="records")
    current_card = {}

def next_card():
    global current_card,flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(french_words)
    print(len(french_words))
    canvas.itemconfig(card_title,text='French',fill="black")
    canvas.itemconfig(card_word,text=current_card['French'],fill="black")
    canvas.itemconfig(canvas_img, image=card_front)
    flip_timer = window.after(3000, translated_word)


def translated_word():
    global  current_card
    canvas.itemconfig(card_title, text='English',fill="white")
    canvas.itemconfig(card_word, text=current_card['English'],fill="white")
    canvas.itemconfig(canvas_img,image=card_back)

def is_known():
    french_words.remove(current_card)
    dataframe = pd.DataFrame(french_words)
    dataframe.to_csv("data/to_learn.csv",index=False)
    next_card()

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("flashy")
window.config(padx=50,pady=50,bg=BACKGROUND_COLOR)

flip_timer = window.after(3000, translated_word)
canvas = Canvas(width=800,height=526)
canvas.config(bg=BACKGROUND_COLOR, highlightthickness=0)
card_front  = PhotoImage(file="images/card_front.png")
card_back  = PhotoImage(file="images/card_back.png")
canvas_img = canvas.create_image(400,263,image=card_front)
card_title = canvas.create_text(400,150,text="Title",font=("Arial",40,"italic"))
card_word = canvas.create_text(400,263,text="Word",font=("Arial",60,"bold"))
canvas.grid(column=0,row=0,columnspan=2)

cross_image = PhotoImage(file="images/wrong.png")
cross_button = Button(image=cross_image, highlightthickness=0,command=next_card)
cross_button.config(padx=50,pady=50)
cross_button.grid(column=0,row=1)

check_image = PhotoImage(file="images/right.png")
check_button = Button(image=check_image, highlightthickness=0,command=is_known)
check_button.grid(column=1,row=1)
next_card()






window.mainloop()

