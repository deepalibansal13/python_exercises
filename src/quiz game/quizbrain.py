class QuizBrain:

    def __init__(self,question_list):
        self.question_number = 0
        self.score = 0
        self.question_list = question_list

    def next_question(self):
        return self.question_list[int(self.question_number)].text

    def get_answer(self):
        return self.question_list[int(self.question_number)].answer

    def still_has_questions(self):
        if (int(self.question_number) < len(self.question_list)):
            return True
        else:
            return False

    def check_answer(self,user_ans):
        if user_ans.upper() == self.question_list[int(self.question_number)].answer.upper():
            print(" Your answer is correct !!")
            self.score += 1
            print(f" your current score is {self.score}/{self.question_number +1}")
            return True
        else:
            print(" your answer is wrong !!")
            return False