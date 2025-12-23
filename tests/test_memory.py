from src.question_analyzer import QuestionAnalyzer
from src.reflection_memory import ReflectionMemory

qa = QuestionAnalyzer()
rm = ReflectionMemory()

questions = [
    "Explain how pointers work in C",
    "What is pointer dereferencing?",
    "Explain pointer arithmetic in C",
    "What is gradient descent?"
]

for q in questions:
    analysis = qa.analyze(q)
    rm.update(analysis)

print("Concept frequency:", rm.summary())
print("Weak areas:", rm.get_weak_areas())
