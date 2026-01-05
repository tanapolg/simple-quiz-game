from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

question_bank = []
for data in question_data:
    question_text = data["question"]
    question_answer = data["correct_answer"]
    question = Question(question_text, question_answer)
    # question = Question(data.get("text"), data.get("answer"))
    question_bank.append(question)

quiz = QuizBrain(question_bank)
while quiz.still_has_questions():
    quiz.next_question()
# quiz.print_final_score()
print("You've completed the quiz.")
print(f"Your final score was: {quiz.score}/{quiz.question_number}.")