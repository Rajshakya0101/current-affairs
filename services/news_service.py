import os
import requests

NEWS_API_URL = "https://newsapi.org/v2/top-headlines"
FALLBACK_NEWS_API_URL = "https://newsapi.org/v2/everything"

def fetch_news():
    api_key = os.getenv("NEWS_API_KEY")
    if not api_key:
        raise ValueError("Missing NEWS_API_KEY environment variable")

    params = {
        "country": "in",
        "pageSize": 5,
        "apiKey": api_key,
    }

    try:
        response = requests.get(NEWS_API_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as exc:
        raise RuntimeError(f"News API request failed: {exc}") from exc

    if data.get("status") != "ok":
        message = data.get("message", "Unknown NewsAPI error")
        raise RuntimeError(f"News API error: {message}")

    articles = data.get("articles", [])
    if not isinstance(articles, list):
        raise RuntimeError("Invalid NewsAPI response format")

    if articles:
        return articles

    # Fallback for cases where top headlines return no articles.
    fallback_params = {
        "q": "India",
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": 5,
        "apiKey": api_key,
    }

    try:
        fallback_response = requests.get(FALLBACK_NEWS_API_URL, params=fallback_params, timeout=10)
        fallback_response.raise_for_status()
        fallback_data = fallback_response.json()
    except requests.RequestException as exc:
        raise RuntimeError(f"Fallback News API request failed: {exc}") from exc

    if fallback_data.get("status") != "ok":
        message = fallback_data.get("message", "Unknown fallback NewsAPI error")
        raise RuntimeError(f"Fallback News API error: {message}")

    fallback_articles = fallback_data.get("articles", [])
    if not isinstance(fallback_articles, list):
        raise RuntimeError("Invalid fallback NewsAPI response format")

    return fallback_articles