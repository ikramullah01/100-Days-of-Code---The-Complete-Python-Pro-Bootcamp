import html

class QuizBrain:

    def __init__(self, q_list):
        self.question_number = 0
        self.score = 0
        self.question_list = q_list
        self.current_question = None

    def still_has_questions(self):
        return self.question_number < len(self.question_list)

    def next_question(self):
        self.current_question = self.question_list[self.question_number]
        self.question_number += 1
        q = html.unescape(self.current_question.text)
        return f"Q.{self.question_number}: {q} "
        # user_answer = input(f"Q.{self.question_number}: {q} (True/False): ")
        # self.check_answer(user_answer)

    def check_answer(self, u_answer):
        correct_answer = self.current_question.correct_answer
        if u_answer.lower() == correct_answer.lower():
            self.score += 1
            return True
            # print("You got it right!")
        else:
            return False

        return self.score
        #     print("You got it wrong!")
        # print(f"The correct answer was:{correct_answer}")
        # print(f"Your current score is: {self.score}/{self.question_number}")
        # print("\n")
