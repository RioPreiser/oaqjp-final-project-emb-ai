""" this is the script for the server """
from flask import Flask, render_template, request

from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)

@app.route('/emotionDetector')
def emotion_endpoint():
    """ implementation for the emotion detector endpoint """
    text = request.args.get("textToAnalyze")
    response = emotion_detector(text)
    if response["dominant_emotion"] is None:
        return "Invalid text! Please try again!."
    return ("For the given statement, the system response is "
            f"'anger': {response['anger']}, "
            f"'disgust': {response['disgust']}, "
            f"'fear': {response['fear']}, "
            f"'joy': {response['joy']} and "
            f"'sadness': {response['sadness']}. "
            f"The dominant emotion is <b>{response['dominant_emotion']}</b>.")

@app.route('/')
def get_index():
    """ main endpoint implementation """
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
            