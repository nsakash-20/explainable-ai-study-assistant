import re

class QuestionAnalyzer:
    def __init__(self):
        self.subject_keywords = {
            "C": ["pointer", "array", "loop", "malloc", "structure"],
            "AIML": [
                "machine learning",
                "gradient descent",
                "neural network",
                "loss function",
                "gradient"
            ],
            "OS": ["process", "thread", "deadlock", "scheduling"],
        }

        self.intent_keywords = {
            "definition": ["what is", "define"],
            "explanation": ["explain how", "explain", "how does"],
            "comparison": ["difference between", "compare"],
            "code": ["write a program", "implement", "code"],
        }

    def analyze(self, question: str) -> dict:
        q = question.lower()

        return {
            "original_question": question,
            "subject": self._detect_subject(q),
            "intent": self._detect_intent(q),
            "concepts": self._extract_concepts(q),
        }

    def _detect_subject(self, question: str) -> str:
        # Prioritize longer phrases first
        for subject, keywords in self.subject_keywords.items():
            for k in sorted(keywords, key=len, reverse=True):
                if k in question:
                    return subject
        return "Unknown"

    def _detect_intent(self, question: str) -> str:
        for intent, phrases in self.intent_keywords.items():
            for p in sorted(phrases, key=len, reverse=True):
                if p in question:
                    return intent
        return "general"

    def _extract_concepts(self, question: str):
        words = re.findall(r'\b[a-zA-Z]+\b', question)
        stopwords = {"what", "is", "how", "explain", "the", "in", "does"}
        return [w for w in words if w not in stopwords and len(w) > 3]
