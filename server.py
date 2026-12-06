"""Flask web interface for the Watson NLP emotion detector."""
from flask import Flask, render_template, request
from requests import RequestException

from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.route('/')
def render_index_page():
    """Display the application's home page."""
    return render_template('index.html')


@app.route('/emotionDetector')
def detect_emotion():
    """Analyze submitted text and return the formatted result."""
    text = request.args.get('textToAnalyze', '')
    try:
        result = emotion_detector(text)
    except RequestException:
        return 'Emotion service unavailable. Please try again.', 503
    if result['dominant_emotion'] is None:
        return 'Invalid text! Please try again!'
    return (
        f"For the given statement, the system response is 'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, 'fear': {result['fear']}, "
        f"'joy': {result['joy']} and 'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
