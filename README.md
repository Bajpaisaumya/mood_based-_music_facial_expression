# Mood-Based Music Recommender
  **Demo video:** [Watch on YouTube](https://youtu.be/u-1cWxOubps)
A web app that detects your facial expression from a camera photo and recommends matching songs from YouTube, in the language you choose.

## Problem
Choosing music that fits your mood takes effort. This app reads the expression on your face and suggests songs that match it.

## Features
- Capture a photo using your webcam
- Detects 7 expressions: happy, sad, angry, neutral, fear, surprise, disgust
- Shows the score for each expression as a bar chart
- Recommends songs through the YouTube Data API and plays them inside the app
- Language options: English, Hindi, Punjabi, Korean, Instrumental
- Photos are processed in memory and are not saved

## Tech Stack
Python, Streamlit, OpenCV, DeepFace (TensorFlow), YouTube Data API v3

## How It Works
1. The user captures a photo in the browser.
2. DeepFace analyzes the face and returns a score for each expression.
3. The highest-scoring expression is mapped to a mood-based search query, combined with the chosen language.
4. The YouTube Data API returns matching songs, which are shown as video players. A "Find Music on YouTube" button is also provided as a fallback.

## Project Structure
```
├── streamlit_app.py     # Streamlit UI, emotion detection, recommendation flow
├── youtube_fetcher.py   # YouTube Data API calls (language-aware search)
├── emotion_detector.py  # Earlier standalone emotion detection script
├── requirements.txt
└── README.md
```

## Run Locally
```bash
git clone https://github.com/Bajpaisaumya/mood_based-_music_facial_expression.git
cd mood_based-_music_facial_expression
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```
Create a `.env` file in the project folder:
```
YOUTUBE_API_KEY=your_key_here
```
To get a key, create a project in the Google Cloud Console, enable **YouTube Data API v3**, and create an API key. Then run:
```bash
streamlit run streamlit_app.py
```
Allow camera access when the browser asks.

## Limitations
- Works on a single photo, so subtle or mixed expressions (for example a closed-mouth smile) can be misclassified.
- Accuracy depends on lighting, camera angle and face visibility.
- Facial expressions are only an estimate of mood, not actual emotion.
- The free YouTube API quota allows roughly 100 searches per day.
- Search results can sometimes include long mixes instead of single songs.

## Future Improvements
- Fine-tune a custom emotion model on a larger dataset
- Real-time video detection
- Save user favorites and listening history