import random

def detect_category(title):
    title = title.lower()

    if "satellite" in title or "space" in title:
        return "Science"
    elif "election" in title or "minister" in title:
        return "Polity"
    elif "bank" in title or "economy" in title:
        return "Economy"
    else:
        return "Current Affairs"


def generate_mcqs(article):
    title = article.get("title", "")
    description = article.get("description", "")

    questions = []

    org_options = [
        "United Nations",
        "World Health Organization",
        "International Monetary Fund",
        "World Trade Organization"
    ]
    correct_answer_org = "United Nations"
    random.shuffle(org_options)

    questions.append({
        "category": detect_category(title),
        "difficulty": "medium",
        "question": f"Which organization is associated with: {title}?",
        "options": org_options,
        "answer": correct_answer_org,
        "explanation": description
    })

    place_options = ["India", "China", "USA", "Global"]
    correct_answer_place = "India"
    random.shuffle(place_options)

    questions.append({
        "category": detect_category(title),
        "difficulty": "medium",
        "question": f"The news '{title}' is related to which region?",
        "options": place_options,
        "answer": correct_answer_place,
        "explanation": description
    })

    static_options = ["New York", "Geneva", "Paris", "London"]
    correct_answer_static = "New York"
    random.shuffle(static_options)

    questions.append({
        "category": "Static GK",
        "difficulty": "easy",
        "question": "Where is the headquarters of the United Nations located?",
        "options": static_options,
        "answer": correct_answer_static,
        "explanation": "The United Nations headquarters is in New York, USA."
    })

    return questions