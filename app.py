import os

from flask import Flask, jsonify, request
from flask_cors import CORS
from dotenv import load_dotenv

from services.news_service import fetch_news
from services.ai_generator import generate_ai_mcqs
from services.mcq_generator import generate_mcqs
from utils.formatter import format_response
from utils.cache_handler import get_cached_quiz, save_cache

load_dotenv()

MIN_QUESTIONS = 15

app = Flask(__name__)
CORS(app)


@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.errorhandler(404)
def not_found(_error):
    return jsonify({"error": "Not Found"}), 404


@app.errorhandler(405)
def method_not_allowed(_error):
    return jsonify({"error": "Method Not Allowed"}), 405

@app.route("/current-affairs-quiz")
def get_quiz():
    try:
        refresh = request.args.get("refresh", "").lower() in {"1", "true", "yes"}

        if not refresh:
            cached_quiz = get_cached_quiz()
            cached_questions = cached_quiz.get("questions", []) if cached_quiz else []
            if cached_quiz and isinstance(cached_questions, list) and len(cached_questions) >= MIN_QUESTIONS:
                return jsonify(cached_quiz)

        articles = fetch_news()[:5]
        all_questions = []

        for article in articles:
            title = article.get("title", "")
            description = article.get("description", "")

            mcqs = generate_ai_mcqs(title, description)

            if not mcqs or not isinstance(mcqs, list) or len(mcqs) == 0:
                mcqs = generate_mcqs(article)

            if len(mcqs) < 3:
                fallback_mcqs = generate_mcqs(article)
                mcqs.extend(fallback_mcqs[: 3 - len(mcqs)])

            all_questions.extend(mcqs[:3])

        if len(all_questions) < MIN_QUESTIONS and articles:
            for article in articles:
                if len(all_questions) >= MIN_QUESTIONS:
                    break
                all_questions.extend(generate_mcqs(article))

        all_questions = all_questions[:MIN_QUESTIONS]

        if not all_questions:
            return jsonify({
                "error": "No quiz questions could be generated from current news",
            }), 502

        final_response = format_response(all_questions)
        save_cache(final_response)

        return jsonify(final_response)

    except ValueError as e:
        return jsonify({
            "error": "Configuration error",
            "details": str(e),
            "hint": "Create a .env file in current_affairs_api and add NEWS_API_KEY=your_key_here",
        }), 400
    except RuntimeError as e:
        return jsonify({
            "error": "Upstream service error",
            "details": str(e),
        }), 502
    except Exception as e:
        return jsonify({
            "error": "Something went wrong while generating quiz",
            "details": str(e)
        }), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)