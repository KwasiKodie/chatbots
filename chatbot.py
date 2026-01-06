import os
from flask import Flask, render_template, request, jsonify
import requests
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

API_KEY = os.environ["OPENAI_API_KEY"]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_response')
def get_response():
    user_message = request.json('message')

    headers = {'Authorization': f'Bearer {API_KEY}', 'Content-Type': 'application/json'}

    response = requests.post(
        'https://api.openai.com/v1/chat/completions',
        headers=headers,
        json=dict(
            model='gpt-4o-mini',
            messages=[{'role':'user','content': user_message}],
            max_tokens=500
        )
    )

    chatbot_reply = response.json()['choices'][0]['message']['content']

    return jsonify({'response': chatbot_reply})

if __name__ == '__main__':
    app.run(debug=True)
