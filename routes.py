from flask import Blueprint, render_template, request, jsonify, session
# Changed: Removed the dot before chatbot_logic
from chatbot_logic import MultiLanguageMedicalChatbot

main = Blueprint('main', __name__)
chatbot = MultiLanguageMedicalChatbot()

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    response = chatbot.chat(data.get('message'), data.get('language'), session)
    return jsonify(response)