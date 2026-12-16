import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from google import genai
from google.genai import types
load_dotenv()
app = Flask(__name__)
@app.get('/')
def home():
    return render_template('index.html')
@app.post('/chat')
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get('message', '')
    if not isinstance(message, str) or not message.strip() or len(message)>8000:
        return jsonify(error='Enter a question of up to 8000 characters.'), 400
    key = os.getenv('GEMINI_API_KEY')
    if not key:
        return jsonify(error='Add your Gemini API key to the .env file and restart the server.'), 503
    history = data.get('history', [])
    contents = []
    if isinstance(history, list):
        for item in history[-20:]:
            if isinstance(item, dict) and item.get('role') in ('user','model') and isinstance(item.get('text'), str):
                contents.append(types.Content(role=item['role'], parts=[types.Part.from_text(text=item['text'][:8000])]))
    contents.append(types.Content(role='user', parts=[types.Part.from_text(text=message)]))
    try:
        client = genai.Client(api_key=key)
        result = client.models.generate_content(model=os.getenv('GEMINI_MODEL','gemini-2.5-flash'), contents=contents, config=types.GenerateContentConfig(system_instruction='You are StudyBuddy AI, a helpful student tutor. Explain clearly, give examples, and acknowledge uncertainty.'))
        return jsonify(reply=result.text or 'No text response was returned. Try another question.')
    except Exception:
        return jsonify(error='AI request failed. Check your API key, model availability, internet connection and quota.'), 502
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
