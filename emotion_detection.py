"""Detect emotions in text using IBM Watson NLP."""
import requests

URL = (
    'https://sn-watson-emotion.labs.skills.network/v1/'
    'watson.runtime.nlp.v1/NlpService/EmotionPredict'
)
HEADERS = {'grpc-metadata-mm-model-id': 'emotion_aggregated-workflow_lang_en_stock'}
EMOTIONS = ('anger', 'disgust', 'fear', 'joy', 'sadness')


def emotion_detector(text_to_analyze):
    """Return five emotion scores and the highest-scoring emotion."""
    empty = dict.fromkeys((*EMOTIONS, 'dominant_emotion'))
    if not text_to_analyze or not text_to_analyze.strip():
        return empty
    response = requests.post(
        URL, json={'raw_document': {'text': text_to_analyze}},
        headers=HEADERS, timeout=30,
    )
    if response.status_code == 400:
        return empty
    response.raise_for_status()
    scores = response.json()['emotionPredictions'][0]['emotion']
    result = {name: scores[name] for name in EMOTIONS}
    result['dominant_emotion'] = max(result, key=result.get)
    return result
