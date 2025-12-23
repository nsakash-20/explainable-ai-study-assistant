from src.question_analyzer import QuestionAnalyzer
qa=QuestionAnalyzer()
q1="Explain how pointers work in C"
q2="What is gradient descent in machine learning?"
print(qa.analyze(q1))
print(qa.analyze(q2))