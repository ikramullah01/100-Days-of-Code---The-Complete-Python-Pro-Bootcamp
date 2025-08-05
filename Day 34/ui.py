from tkinter import *
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"

class QuizInterface:
    def __init__(self,quiz_brain:QuizBrain):
        self.quiz = quiz_brain
        self.window = Tk()
        self.window.config(width=400,height=500,bg=THEME_COLOR,padx=20,pady=40)

        self.score_label = Label(text=f"Score: 0",bg=THEME_COLOR,fg="white")
        self.score_label.grid(column=1,row=0)

        self.canvas = Canvas(width=300, height=250,bg="white")
        self.canvas.grid(column=0, row=1,columnspan=2,pady=50)
        self.question_text = self.canvas.create_text(
            150, 125,
            text="Question goes here",
            font=("Arial",20,"italic"),
            width=280
        )

        true_img = PhotoImage(file="images/true.png")
        self.true_btn = Button(image=true_img,highlightthickness=0,command=self.true_button)
        self.true_btn.grid(column=0,row=2)

        false_img = PhotoImage(file="images/false.png")
        self.false_btn = Button(image=false_img,highlightthickness=0,command=self.false_button)
        self.false_btn.grid(column=1, row=2)

        self.next_question()

        self.window.mainloop()

    def next_question(self):
        self.canvas.config(bg="white")
        self.score_label.config(text=f"Score: {self.quiz.score}")
        if self.quiz.still_has_questions():
            text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text,text=text)
        else:
            self.canvas.itemconfig(self.question_text,text=f"Quiz ended, Your score: {self.quiz.score}")
            self.true_btn.config(state="disabled")
            self.false_btn.config(state="disabled")

    def true_button(self):
        self.give_feedback(self.quiz.check_answer("True"))


    def false_button(self):
        self.give_feedback(self.quiz.check_answer("False"))


    def give_feedback(self,is_right):
        if is_right:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")

        self.window.after(1000,self.next_question)

