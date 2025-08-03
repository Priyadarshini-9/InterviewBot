# utils/evaluator.py

def evaluate_answer(question, user_answer):
    """
    Evaluates the user's answer based on simple keyword matching.

    Args:
        question (str): The interview question.
        user_answer (str): The candidate's answer.

    Returns:
        Tuple[int, str]: Score out of 100, and feedback string.
    """

    # Define some example keywords for a few common questions
    keyword_map = {
        "What is a linked list": ["node", "pointer", "dynamic", "memory", "data structure"],
        "What is a stack": ["LIFO", "last in", "first out", "push", "pop"],
        "Explain inheritance": ["reuse", "parent", "child", "extends", "OOP"],
        "Explain polymorphism": ["override", "overload", "runtime", "compile time", "OOP"],
    }

    # Get keywords based on the question (default to empty list)
    keywords = []
    for key, words in keyword_map.items():
        if key.lower() in question.lower():
            keywords = words
            break

    # Count how many keywords are in the user answer
    match_count = sum(1 for kw in keywords if kw.lower() in user_answer.lower())

    # Calculate score
    if not keywords:
        score = 50  # neutral score for unknown questions
        feedback = "Answer recorded. Couldn’t match question to known keywords."
    else:
        score = int((match_count / len(keywords)) * 100)
        if score > 80:
            feedback = "Excellent answer! Covered most key concepts."
        elif score > 50:
            feedback = "Good answer. Can be improved by mentioning more details."
        else:
            feedback = "Needs improvement. Try including key concepts like: " + ", ".join(keywords)

    return score, feedback
