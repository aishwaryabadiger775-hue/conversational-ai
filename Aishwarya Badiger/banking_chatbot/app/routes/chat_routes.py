from flask import Blueprint, request, jsonify, render_template
from ..services.chat_service import get_bot_response

chat_bp = Blueprint('chat', __name__)

@chat_bp.route('/')
def home():
    return render_template('index.html')

@chat_bp.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message')
    if not user_message:
        return jsonify({'response': "Please send a message."})
    
    bot_response = get_bot_response(user_message)
    return jsonify({'response': bot_response})
