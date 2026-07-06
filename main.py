from question_model import Question
from data import question_data
from quiz_brain import Quiz_Brain
question_bank=[]
for questions in question_data:
    q_text=questions["text"]
    q_answer=questions["answer"]
    new_question=Question(q_text,q_answer)
    question_bank.append(new_question)
Quiz=Quiz_Brain(question_bank)
while Quiz.still_has_question():
    Quiz.next_question()

print("you have completed the quiz")
