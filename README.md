# 🧠 Explainable AI Study Assistant

![Python](https://img.shields.io/badge/python-3.x-blue)

## Overview

An engineer-grade **Explainable AI Study Assistant** designed to *think before it teaches*.

Unlike traditional AI tutors or chatbots that directly generate answers, this system explicitly:

* Decomposes a question
* Plans a reasoning strategy
* Explains concepts from first principles (Feynman style)
* Reflects on learner weak areas over time

The focus is on **systems intelligence and explainability**, not UI or large ML models.

---

## Problem Motivation

Most AI-based learning tools act as black boxes:

* They provide answers without showing reasoning
* They don’t adapt to how a learner struggles
* They optimize for output, not understanding

This project explores a different idea:

> *What if an AI exposed its thinking the way a good teacher does?*

---

## Core Design Philosophy

* ❌ Not a chatbot

* ❌ Not a large ML model

* ❌ Not a fancy UI

* ✅ Reasoning-driven architecture

* ✅ Transparent thinking

* ✅ Concept-first teaching

---

## System Architecture

The assistant is composed of four independent but connected components:

### 1️⃣ Question Analyzer

* Identifies the subject domain (e.g., C, AIML)
* Detects user intent (definition, explanation, etc.)
* Extracts core concepts from the question

### 2️⃣ Reasoning Planner

* Converts extracted concepts into a structured reasoning plan
* Enforces first-principles ordering
* Makes the system’s thinking explicit and inspectable

### 3️⃣ Feynman Explainer

* Generates simple, intuitive explanations
* Uses analogies and plain language
* Focuses on understanding before details

### 4️⃣ Reflection Memory

* Tracks concept frequency across sessions
* Identifies repeated struggles
* Surfaces learner weak areas over time

---

## Execution Flow

```
User Question
     ↓
Question Analyzer
     ↓
Reasoning Planner
     ↓
Feynman Explainer
     ↓
Reflection Memory
```

Each step is modular, visible, and testable.

---

## How to Run

### Prerequisites

* Python 3.x installed

### Steps

1. Clone the repository

   ```bash
   git clone https://github.com/nsakash-20/explainable-ai-study-assistant.git
   ```

2. Navigate to the project root

   ```bash
   cd explainable-ai-study-assistant
   ```

3. Run the assistant demo

   ```bash
   python demo/run_assistant.py
   ```

4. Ask questions such as:

   * Explain pointers in C
   * What is gradient descent?
   * Why do we need normalization in machine learning?

---

## Example Output

The system displays:

* A clear reasoning plan
* A first-principles explanation
* Reflection on learner weak areas

All reasoning steps are visible to the user.

---

## Technologies Used

* Python
* Modular, rule-based system design
* No external AI APIs or large language models

---

## Why This Project Is Different

* Prioritizes reasoning over answer generation
* Separates thinking from explanation
* Mirrors how human teachers reason and adapt

This makes the assistant **explainable by design**.

---

## Future Improvements

* Adaptive explanations based on weak areas
* Concept-level feedback loops
* Visualization of learning progress

---

## Contributing

Contributions, issues, and suggestions are welcome.

---

## License

This project is open-source and intended for educational use.

---

*Built as a systems-thinking exploration into explainable AI for education.*

*This project was built as a guided systems-thinking exercise with AI-assisted ideation and debugging support.*
