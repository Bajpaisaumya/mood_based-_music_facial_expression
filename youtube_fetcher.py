import os
import html
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("YOUTUBE_API_KEY")

MOOD_QUERIES = {
    "happy": "happy upbeat songs",
    "sad": "sad emotional songs",
    "angry": "intense rock songs",
    "neutral": "calm chill songs",
    "surprise": "energetic party songs",
    "fear": "soothing relaxing songs",
    "disgust": "calm soothing songs",
}

LANGUAGE_CODES = {
    "English": "en",
    "Hindi": "hi",
    "Punjabi": "pa",
    "Korean": "ko",
}

REGION_CODES = {
    "Hindi": "IN",
    "Punjabi": "IN",
    "Korean": "KR",
}

def get_songs(emotion, language="English", max_results=5):
    query = f"{language} {MOOD_QUERIES.get(emotion, 'popular songs')}"
    params = {
        "part": "snippet",
        "q": query,
        "type": "video",
        "videoCategoryId": "10",  # Music category
        "maxResults": max_results,
        "videoDuration": "medium",
        "key": API_KEY,
    }
    if language in LANGUAGE_CODES:
        params["relevanceLanguage"] = LANGUAGE_CODES[language]
    if language in REGION_CODES:
        params["regionCode"] = REGION_CODES[language]
    r = requests.get(
        "https://www.googleapis.com/youtube/v3/search",
        params=params, timeout=30,
    )
    r.raise_for_status()
    return [
        {
            "title": html.unescape(i["snippet"]["title"]),
            "channel": i["snippet"]["channelTitle"],
            "url": f"https://www.youtube.com/watch?v={i['id']['videoId']}",
        }
        for i in r.json().get("items", [])
    ]

if __name__ == "__main__":
    for s in get_songs("happy", "Hindi"):
        print(s["title"], "-", s["url"])