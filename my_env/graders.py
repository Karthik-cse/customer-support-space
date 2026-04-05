from typing import List

def grader_easy(action_class: str, correct_class: str) -> float:
    """Easy task: classify email correctly"""
    return 1.0 if action_class == correct_class else 0.0

def grader_medium(action_class: str, correct_class: str, response: str) -> float:
    """Medium: classify correctly + response contains keyword"""
    score = 0.0
    if action_class == correct_class:
        score += 0.6
    if "thank" in response.lower() or "apolog" in response.lower():
        score += 0.4
    return score

def grader_hard(action_class: str, correct_class: str, response: str, urgency_words: List[str]) -> float:
    """Hard: correct classification + meaningful response + urgency words handled"""
    score = 0.0
    if action_class == correct_class:
        score += 0.5
    if any(word in response.lower() for word in ["resolve", "immediately", "priority"]):
        score += 0.3
    if len(response.split()) > 5:
        score += 0.2
    return min(score, 1.0)