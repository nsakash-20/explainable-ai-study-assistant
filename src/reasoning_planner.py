# reasoning_planner.py
class ReasoningPlanner:
    def build_plan(self, analysis: dict) -> list:
        subject = analysis.get("subject")
        intent = analysis.get("intent")
        raw_concepts = analysis.get("concepts", [])

        concepts = self._filter_concepts(raw_concepts)

        plan = []

        if intent == "definition":
            plan.append("Provide a clear definition of the concept")
            plan.append("Explain why the concept is needed")
            return plan

        if intent == "explanation":
            plan.append("Define the core concept")
            plan.append("Explain the fundamental principle behind it")

            for concept in concepts:
                plan.append(f"Explain how {concept} works")

            plan.append("Connect the concept to practical examples")

        elif intent == "comparison":
            plan.append("Define both concepts")
            plan.append("List similarities")
            plan.append("List differences")
            plan.append("Give a clear conclusion")

        elif intent == "code":
            plan.append("Explain the problem to be solved")
            plan.append("Break the solution into steps")
            plan.append("Write the code with explanation")

        else:
            plan.append("Clarify the intent of the question")

        return plan

    def _filter_concepts(self, concepts: list) -> list:
        noise = {"work", "works", "using", "used", "make"}
        return [c for c in concepts if c not in noise]

