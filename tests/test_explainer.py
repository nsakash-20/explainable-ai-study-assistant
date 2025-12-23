from src.question_analyzer import QuestionAnalyzer
from src.reasoning_planner import ReasoningPlanner
from src.feynman_explainer import FeynmanExplainer

qa = QuestionAnalyzer()
rp = ReasoningPlanner()
fe = FeynmanExplainer()

analysis = qa.analyze("Explain how pointers work in C")
plan = rp.build_plan(analysis)
explanations = fe.explain(plan)

for e in explanations:
    print("-", e)
