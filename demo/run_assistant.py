import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.question_analyzer import QuestionAnalyzer
from src.reasoning_planner import ReasoningPlanner
from src.feynman_explainer import FeynmanExplainer
from src.reflection_memory import ReflectionMemory

qa = QuestionAnalyzer()
rp = ReasoningPlanner()
fe = FeynmanExplainer()
rm = ReflectionMemory()

while True:
    question = input("\nEnter a concept you want to truly understand (type 'exit' to stop): ")
    if question.lower() == "exit":
        break

    analysis = qa.analyze(question)
    plan = rp.build_plan(analysis)
    explanation = fe.explain(plan)
    rm.update(analysis)

    print("\n==========\n🧠 Reasoning Plan:\n==========")
    for step in plan:
        print("-", step)

    print("\n=========\n📘 Explanation:\n=========")
    for line in explanation:
        print("-", line)

    print("\n=========\n📊 Weak Areas So Far:\n=========", rm.get_weak_areas())

