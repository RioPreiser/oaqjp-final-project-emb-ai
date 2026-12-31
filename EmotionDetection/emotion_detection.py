""" emotion detector """
import requests
import json

def emotion_detector(text_to_analyze):
    """ requests to watson to determine the emotion of the text """
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    header =  {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    input =  { "raw_document": { "text": text_to_analyze } }
    response = requests.post(url, json=input, headers = header)
    if response.status_code == 400:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None,
        }
    json_response = json.loads(response.text)
    emotion = json_response["emotionPredictions"][0]["emotion"]
    
    max = (None, 0)
    for key, value in emotion.items():
        if float(value) > max[1]:
            max = (key, float(value))
    emotion["dominant_emotion"] = max[0]

    return emotion
