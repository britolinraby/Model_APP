from flask import Flask, render_template_string, request
from dotenv import load_dotenv
import os
import google.genai as genai
from flask import session, redirect, url_for

# Load environment variables
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = "gemini-2.5-flash-lite"

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)

# HTML template
HTML = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Ask B - Gemini Powered</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #e3ecfa;
            margin: 0;
            padding: 0;
        }
        .main-layout {
            display: flex;
            justify-content: center;
            align-items: flex-start;
            min-height: 100vh;
        }
        .sidebar {
            width: 340px;
            background: #eaf2fb;
            border-radius: 10px 0 0 10px;
            box-shadow: 0 2px 16px #b3c6e6;
            padding: 24px 12px 24px 24px;
            height: 500px;
            overflow-y: auto;
            margin-top: 40px;
        }
        .sidebar h2 {
            color: #1956a6;
            font-size: 1.2em;
            margin-bottom: 18px;
            text-align: left;
        }
        .history-entry {
            margin-bottom: 14px;
        }
        .history-entry .user {
            color: #1956a6;
            font-weight: bold;
        }
        .history-entry .ai {
            color: #0a2e5c;
            margin-left: 10px;
        }
        .container {
            width: 500px;
            margin-top: 40px;
            background: #f7faff;
            padding: 28px;
            border-radius: 0 10px 10px 0;
            box-shadow: 0 2px 16px #b3c6e6;
            display: flex;
            flex-direction: column;
            align-items: stretch;
        }
        h1 {
            text-align: center;
            color: #1956a6;
            margin-bottom: 24px;
            letter-spacing: 1px;
        }
        .chat-box {
            height: 220px;
            overflow-y: auto;
            background: #eaf2fb;
            border-radius: 8px;
            padding: 16px;
            margin-bottom: 18px;
            border: 1px solid #b3c6e6;
            box-sizing: border-box;
        }
        form {
            display: flex;
            gap: 10px;
        }
        input[type=text] {
            flex: 1;
            padding: 10px;
            border-radius: 5px;
            border: 1px solid #7fa7e0;
            background: #f7faff;
            color: #0a2e5c;
        }
        button {
            padding: 10px 22px;
            border-radius: 5px;
            border: none;
            background: #1956a6;
            color: #fff;
            cursor: pointer;
            font-weight: bold;
            letter-spacing: 0.5px;
            transition: background 0.2s;
        }
        button:hover {
            background: #0a2e5c;
        }
    </style>
</head>
<body>
    <div class="main-layout">
        <div class="sidebar">
            <h2>Conversation History</h2>
            {% if chat_history %}
                {% for msg in chat_history %}
                    <div class="history-entry">
                        {% if msg.role == 'user' %}
                            <span class="user">You:</span> <span>{{ msg.text }}</span>
                        {% elif msg.role == 'ai' %}
                            <span class="ai">B:</span> <span>{{ msg.text }}</span>
                        {% endif %}
                    </div>
                {% endfor %}
            {% else %}
                <div style="color:#888;">No conversation yet.</div>
            {% endif %}
        </div>
        <div class="container">
            <h1>Ask B - Gemini Powered</h1>
            <div class="chat-box">
                {% if chat_history and chat_history|length > 0 %}
                    {% set last = chat_history[-2:] %}
                    {% for msg in last %}
                        {% if msg.role == 'user' %}
                            <div class="user"><b>You:</b> {{ msg.text }}</div>
                        {% elif msg.role == 'ai' %}
                            <div class="ai"><b>B:</b> {{ msg.text }}</div>
                        {% endif %}
                    {% endfor %}
                {% else %}
                    <div style="color:#888;">No conversation yet. Start by asking a question!</div>
                {% endif %}
            </div>
            <form method="post" style="margin-top: 10px;" id="chat-form">
                <input type="text" name="question" placeholder="Type your question..." required autofocus id="question-input">
                <button type="submit">Ask</button>
                <button type="submit" name="clear" value="1" style="background:#aaa;" onclick="document.getElementById('question-input').removeAttribute('required');">Clear</button>
            </form>
        </div>
    </div>
</body>
</html>
'''

app = Flask(__name__)
app.secret_key = 'askb-gemini-demo-key'

@app.route('/', methods=['GET', 'POST'])
def index():
    if 'history' not in session:
        session['history'] = []
    if request.method == 'POST':
        if 'clear' in request.form:
            session['history'] = []
            session.modified = True
            # Render the cleared chat immediately
            chat_history = []
            return render_template_string(HTML, chat_history=chat_history)
        question = request.form.get('question')
        try:
            response = client.models.generate_content(model=MODEL_NAME, contents=question)
            answer = response.candidates[0].content.parts[0].text.strip()
        except Exception as e:
            answer = f"Sorry, there was an error: {e}"
        # Add to chat history, keep only last 20 messages
        session['history'].append({'role': 'user', 'text': question})
        session['history'].append({'role': 'ai', 'text': answer})
        session['history'] = session['history'][-20:]
        session.modified = True
        # Do NOT redirect, just fall through to render the template so errors are visible
    # Prepare chat history for display
    chat_history = session.get('history', [])
    return render_template_string(HTML, chat_history=chat_history)

if __name__ == '__main__':
    app.run(debug=True)
