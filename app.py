from flask import Flask, request, jsonify
from youtube_transcript_api import YouTubeTranscriptApi
from flask_cors import CORS # ضروري للسماح للمتصفح بالوصول للخادم

app = Flask(__name__)
CORS(app) 

@app.route('/get-transcript')
def get_transcript():
    video_id = request.args.get('id')
    try:
        # يحاول جلب النص بالعربية أولاً، وإذا لم يجد يجلب الإنجليزية
        transcript = YouTubeTranscriptApi.get_transcript(video_id, languages=['ar', 'en'])
        return jsonify(transcript)
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    print("الخادم يعمل الآن على http://127.0.0.1:5000")
    app.run(debug=True, port=5000)