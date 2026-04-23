from datetime import datetime

def format_response(questions):
    return {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "exam": "SSC/Railway",
        "questions": questions
    }