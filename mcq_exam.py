#mcq examination in dictionary with 5 questions and answers on basics to programming
mcq_exam = {
    "What is the output of print(2 + 3)?": "5",
    "Which keyword is used to define a function in Python?": "def",
    "What is the correct way to create a list in Python?": "my_list = [1, 2, 3]",
    "How do you comment a single line in Python?": "# This is a comment",   
    "What is the output of print(10 // 3)?": "3"
}   
# Function to conduct the MCQ examination
def conduct_exam(exam):
    score = 0
    for question, answer in exam.items():
        user_answer = input(question + " ")
        if user_answer.strip().lower() == answer.lower():
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The correct answer is: {answer}")
    print(f"Your final score is: {score}/{len(exam)}")
# Conduct the MCQ examination
conduct_exam(mcq_exam)
