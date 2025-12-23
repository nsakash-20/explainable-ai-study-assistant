from src.reasoning_planner import ReasoningPlanner
from src.question_analyzer import QuestionAnalyzer

qa = QuestionAnalyzer()
rp = ReasoningPlanner()

analysis = qa.analyze("Explain how pointers work in C")
plan = rp.build_plan(analysis)

for step in plan:
    print("-", step)
