# reflection_memory.py

from collections import defaultdict

class ReflectionMemory:
    def __init__(self):
        # Tracks how often each concept appears
        self.concept_frequency = defaultdict(int)

    def update(self, analysis: dict):
        concepts = analysis.get("concepts", [])
        for concept in concepts:
            self.concept_frequency[concept] += 1

    def get_weak_areas(self, threshold: int = 2) -> list:
        """
        Returns concepts that appear more than 'threshold' times.
        These are likely weak areas.
        """
        return [
            concept
            for concept, count in self.concept_frequency.items()
            if count >= threshold
        ]

    def summary(self) -> dict:
        return dict(self.concept_frequency)
