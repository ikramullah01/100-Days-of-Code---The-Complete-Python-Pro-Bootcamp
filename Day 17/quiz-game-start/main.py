from data import question_data
from question_model import Question
from quiz_brain import QuizBrain


questions_bank = []
for q in question_data:
    questions_bank.append(Question(q["question"],q["correct_answer"]))

quiz = QuizBrain(questions_bank)
while quiz.still_has_questions():
    quiz.next_question()

quiz.final_score()
