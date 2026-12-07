from question import Question
import question_data
from quizbrain import QuizBrain

my_user = Question(" ", "true")
second_user = Question(" ", "true")

ques_data = []

for x in question_data.data:
    ques_data.append(Question(x['text'],x['answer']))

brain = QuizBrain(ques_data)

while brain.still_has_questions():
    user_answer = input( f" Q{brain.question_number +1}: {brain.next_question()} True or False?  ")
    brain.check_answer(user_answer)
    brain.question_number += 1

print(f"Your total score is : {brain.score}")

