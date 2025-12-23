# feynman_explainer.py

class FeynmanExplainer:
    def explain(self, reasoning_plan: list) -> list:
        explanations = []

        for step in reasoning_plan:
            explanations.append(self._explain_step(step))

        return explanations

    def _explain_step(self, step: str) -> str:
        step = step.lower()

        if "define the core concept" in step:
            return (
                "We start by clearly understanding what the concept means. "
                "If you can’t explain it in simple words, you don’t really know it."
            )

        if "fundamental principle" in step:
            return (
                "Every concept is based on a basic idea. "
                "Here we look at the simple rule or principle that makes everything work."
            )

        if "pointer" in step:
            return (
                "A pointer is like a label that stores the address of something, "
                "not the value itself. Just like a house address tells you where the house is."
            )

        if "practical examples" in step:
            return (
                "Finally, we connect the idea to real situations. "
                "Examples help your brain remember and apply the concept."
            )

        return "This step helps build understanding step by step."
