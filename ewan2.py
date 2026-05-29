from flask import Flask, request, Response, send_from_directory
from flask_cors import CORS
from ollama import chat

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/chat', methods=['POST'])
def chat_route():
    data = request.get_json()

    if not data or 'message' not in data:
        return "No message provided", 400

    user_input = data['message']

    def generate():

        stream = chat(
            model="llama3",
            messages=[
                {
                    "role": "user",
                    "content": user_input
                }
            ],
            stream=True
        )

        for chunk in stream:

            if (
                "message" in chunk and
                "content" in chunk["message"]
            ):

                yield chunk["message"]["content"]

    return Response(
        generate(),
        mimetype='text/plain'
    )

if __name__ == '__main__':
    app.run(
        host='127.0.0.1',
        port=8000,
        debug=True
    )