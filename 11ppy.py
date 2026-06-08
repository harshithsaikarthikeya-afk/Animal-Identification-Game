from tkinter import *
from tkinter import messagebox
import random

root = Tk()
root.title("Animal Identification Game")
root.geometry("500x350")

animals = {
    "Lion": "Lion",
    "Tiger": "Tiger",
    "Elephant": "Elephant",
    "Monkey": "Monkey"
}

score = 0

def new_question():
    global current_animal

    current_animal = random.choice(list(animals.keys()))
    animal_label.config(text=current_animal)

def check_answer():
    global score

    answer = answer_entry.get()

    if answer.lower() == current_animal.lower():
        score += 1
        score_label.config(text=f"Score: {score}")
        messagebox.showinfo("Correct", "Correct Answer!")
    else:
        messagebox.showerror("Wrong", "Wrong Answer!")

    answer_entry.delete(0, END)
    new_question()

title = Label(root,
              text="ANIMAL IDENTIFICATION GAME",
              font=("Arial", 14, "bold"))
title.pack(pady=10)

animal_label = Label(root,
                     text="Animal",
                     font=("Arial", 18))
animal_label.pack(pady=20)

answer_entry = Entry(root, width=25)
answer_entry.pack(pady=10)

Button(root,
       text="Submit Answer",
       command=check_answer).pack(pady=5)

score_label = Label(root,
                    text="Score: 0",
                    font=("Arial", 12))
score_label.pack(pady=10)

new_question()

root.mainloop()
